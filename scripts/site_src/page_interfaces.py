"""Generator for interfaces.html (接口契约)."""

from __future__ import annotations

from .chrome import AUDIT_DATE, REV_SHORT, gh_blob, gh_commit, wrap_page

INTERFACES_CSS = """
.contract-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin-top: 12px; }
.contract-card { border: 1px solid #e1ebed; border-radius: 14px; padding: 15px 17px; background: #fbfdfd; }
.contract-card h3 { margin: 0 0 6px; font-size: 15.5px; color: #0e3d42; display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
.contract-card p { font-size: 13.8px; line-height: 1.7; color: #36525b; }
.contract-card ul { margin: 8px 0 0; padding-left: 18px; font-size: 13.6px; color: #355059; }
.contract-card li + li { margin-top: 4px; }
.err-group { margin-top: 14px; }
.err-tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 7px; }
.err-tags code { font-size: 12.2px; padding: 3px 7px; }
@media (max-width: 820px) {
  .contract-grid { grid-template-columns: minmax(0, 1fr); }
}
"""


def build_interfaces_html() -> str:
    main_html = f"""    <div class="intro">
      <div>
        <h1>接口契约</h1>
        <p class="u-sub">从 WebSocket / Live / Python 入口追到三层线缆协议、DuplexFence、确认机制、Plugin SPI 与错误码边界</p>
      </div>
      <p class="baseline">实现基线 <a href="{gh_commit()}" target="_blank" rel="noopener noreferrer"><code>{REV_SHORT}</code></a> · <time datetime="{AUDIT_DATE}">{AUDIT_DATE}</time></p>
    </div>

    <nav class="jump-links" aria-label="接口章节">
      <a href="#flows">接口时序</a>
      <a href="#ports">接入面与端口</a>
      <a href="#protocol">三层协议</a>
      <a href="#ack-contracts">Fence 与确认契约</a>
      <a href="#spi">Plugin SPI</a>
      <a href="#deploy-contract">部署与能力派生</a>
      <a href="#errors">错误码</a>
      <a href="#sdk-cli">SDK 与 CLI</a>
    </nav>

    <section id="flows" class="panel" aria-labelledby="flows-title">
      <h2 id="flows-title">接口时序</h2>
      <p>以下链接直接定位到架构全景页中对应的 Mermaid 交互时序图并自动展开：</p>
      <div class="chart-links">
        <a href="./index.html#interfaces-01-session-lifecycle">建连、预热与断线恢复</a>
        <a href="./index.html#interfaces-02-minicpm-unit-flow">MiniCPM Unit 流转与 Commit 确认</a>
        <a href="./index.html#interfaces-03-resident-interrupt">驻留打断 vs 换 Epoch 交接</a>
        <a href="./index.html#interfaces-04-qwen-turn-calibration">Qwen3 VAD/SmartTurn 与回放校准</a>
        <a href="./index.html#interfaces-05-input-clock-ack">输入时钟按序确认与 IPC</a>
        <a href="./index.html#interfaces-06-action-capture-tools">工具调用闭环与 ActionCapture</a>
      </div>
    </section>

    <section id="ports" class="panel" aria-labelledby="ports-title">
      <h2 id="ports-title">公开接入面与双栈端口</h2>
      <p>全双工服务存在两套互斥启动路径：<strong><code>DuplexOmni</code> 统一全双工栈</strong>（<code>session_mode: duplex</code>）与 <strong>OpenAI Live 独立栈</strong>（<code>AsyncOmni</code> + <code>live_session_config</code>）。</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="公开端口与交接物">
        <table class="wide">
          <thead><tr><th scope="col">入口 / 端口</th><th scope="col">归属与启动条件</th><th scope="col">核心交接物与约束</th><th scope="col">源码位置</th></tr></thead>
          <tbody>
            <tr>
              <th scope="row"><code>WS /v1/realtime</code><br/><code>WS /v1/duplex</code></th>
              <td><code>DuplexOmni</code>（<code>session_mode: duplex</code>）<br/><code>?duplex=1/true/on</code> 或缺省均入全双工</td>
              <td>JSON 三层协议帧；受 Warmup 屏障保护；<code>api_server_count &gt; 1</code> 仅允许 <code>least_sessions</code> 且 <code>supports_session_resume=False</code>（否则返回 <code>multi_api_duplex_unsupported</code> / WS 1008）</td>
              <td>{gh_blob("vllm_omni/entrypoints/openai/api_server.py#L2127-L2238", "api_server.py:2127–2238")}<br/>{gh_blob("vllm_omni/entrypoints/duplex/serving.py#L141-L429", "serving.py:141–429")}</td>
            </tr>
            <tr>
              <th scope="row"><code>WS /v1/live/sessions</code></th>
              <td><code>AsyncOmni</code>（非 <code>DuplexOmni</code>）<br/>仅 MiniCPM-o 4.5 与 PersonaPlex</td>
              <td>精简 Live 协议（6 条客户端事件：<code>session.start/update/close</code>、<code>input_audio.append/mute/unmute</code>）；强制 <code>api_server_count == 1</code>；每会话单可续写请求，无 Barge-In/断线恢复/ActionCapture</td>
              <td>{gh_blob("vllm_omni/entrypoints/openai/live/serving.py#L24-L129", "live/serving.py")}<br/>{gh_blob("vllm_omni/entrypoints/openai/live/protocol.py#L42-L252", "live/protocol.py")}</td>
            </tr>
            <tr>
              <th scope="row"><code>POST /v1/chat/completions</code></th>
              <td><code>DuplexOmni</code> 可选复用</td>
              <td>仅当 <code>not session_only</code> 且 <code>duplex_capabilities.supports_chat_completions=True</code>（如 Qwen3-Omni）时挂载；启用 <code>--duplex-engine-backend-as-process</code> 后禁用</td>
              <td>{gh_blob("vllm_omni/entrypoints/openai/api_server.py#L896-L960", "api_server.py:896–960")}</td>
            </tr>
            <tr>
              <th scope="row"><code>DuplexOmni</code> / <code>DuplexSessionHandle</code></th>
              <td>进程内 Python API（<code>InlineDuplexClient</code> 底层）</td>
              <td>直接提交 Typed Command、异步消费事件流；<strong>唯一支持</strong> <code>collect_action_records(session_id)</code> 的入口（仅进程内且会话关闭后）</td>
              <td>{gh_blob("vllm_omni/entrypoints/duplex_omni.py#L88-L520", "duplex_omni.py:88–520")}</td>
            </tr>
            <tr>
              <th scope="row"><code>ProcessDuplexEngineClient</code></th>
              <td><code>--duplex-engine-backend-as-process</code></td>
              <td>POSIX <code>spawn</code> 子进程 + <code>socketpair</code> + MessagePack；隔离前端 GIL，强制 <code>session_only=True</code>（禁 chat 与 ActionCapture）</td>
              <td>{gh_blob("vllm_omni/engine/duplex/process_engine.py#L294-L460", "process_engine.py:294–460")}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="protocol" class="panel" aria-labelledby="protocol-title">
      <h2 id="protocol-title">三层协议契约与断线日志</h2>
      <p>线缆编解码拆为 <code>vllm_omni/protocol/realtime/</code>（运行时无关 OpenAI Realtime GA 基线）与 <code>vllm_omni/protocol/duplex/</code>（全双工扩展），传输层 <code>RealtimeEnvelope</code> 在进入会话前拦截 <code>session.resume</code> 与 <code>session.event_ack</code>。</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="三层协议清单">
        <table class="wide">
          <thead><tr><th scope="col">分层</th><th scope="col">客户端命令（共 19 条 + 2 传输控制）</th><th scope="col">服务端核心事件</th><th scope="col">源码依据</th></tr></thead>
          <tbody>
            <tr>
              <th scope="row"><span class="badge badge-teal">Tier 1 · Realtime GA</span></th>
              <td><code>session.update</code>、<code>input_audio_buffer.append</code>、<code>commit</code>、<code>clear</code>、<code>output_audio_buffer.clear</code>、<code>response.create</code>、<code>response.cancel</code>、<code>conversation.item.create</code>、<code>delete</code>、<code>truncate</code>（外加 <code>retrieve</code> 映射为 <code>SignalTurn</code>）</td>
              <td><code>session.created/updated</code>、<code>response.created/done</code>、<code>response.output_audio.delta/done</code>、<code>response.output_audio_transcript.delta/done</code>、<code>response.output_text.delta/done</code>、<code>response.function_call_arguments.delta/done</code>、<code>input_audio_buffer.committed/cleared/speech_started/speech_stopped</code>、<code>output_audio_buffer.cleared</code>、<code>error</code></td>
              <td>{gh_blob("vllm_omni/protocol/realtime/commands.py#L46-L112", "realtime/commands.py")}<br/>{gh_blob("vllm_omni/protocol/realtime/events.py#L138-L397", "realtime/events.py")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-blue">Tier 2 · 兼容扩展字段</span></th>
              <td><code>input_audio_buffer.append</code> 新增 <code>format</code>、<code>sample_rate_hz</code>、<code>is_speech</code>、<code>video_frames</code>、<code>duration_ms</code>、<code>audio_end_ms</code>、<code>hints</code>；<code>commit</code> 新增 <code>final</code>、<code>create_response</code>、<code>is_speech</code>、<code>realtime_item_id</code></td>
              <td>在标准事件 <code>metadata</code> 中携带 <code>duplex_event</code>、<code>vllm_omni.stage_metrics</code>、<code>vllm_omni.response_request_metrics</code>，以及 <code>committed.processing_required</code> 与 <code>epoch</code></td>
              <td>{gh_blob("vllm_omni/protocol/duplex/commands.py#L51-L88", "duplex/commands.py:51–88")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-purple">Tier 3 · Duplex 专属</span></th>
              <td><code>input.text.append</code>、<code>input.cancel</code>、<code>barge_in</code>、<code>function_call.cancel</code>、<code>turn.signal</code>、<code>playback.ack</code>、<code>session.heartbeat</code>、<code>session.stats.get</code>、<code>session.close</code></td>
              <td><code>response.listen</code>、<code>response.speak</code>、<code>overlap.decision</code>、<code>playback.acknowledged</code>、<code>input_audio_buffer.processed</code>、<code>duplex.input.processed</code>、<code>turn.event</code>、<code>session.resumed/replaced/resync_required/closed/expired/heartbeat_ack/stats</code></td>
              <td>{gh_blob("vllm_omni/protocol/duplex/commands.py#L94-L162", "duplex/commands.py:94–162")}<br/>{gh_blob("vllm_omni/protocol/duplex/events.py#L204-L410", "duplex/events.py:204–410")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-amber">传输控制与日志</span></th>
              <td><code>session.resume</code>（携带 <code>session_id</code>、<code>resume_token</code>、<code>last_received_server_event_seq</code>）、<code>session.event_ack</code></td>
              <td><code>DuplexEventJournal</code> 按单调 <code>server_event_seq</code> 缓存最多 <strong>8 MiB</strong>；断线宽限期默认 <strong>30 s</strong>；日志溢出返回致命 <code>session.resync_required</code>；Token 每次恢复强制轮换</td>
              <td>{gh_blob("vllm_omni/entrypoints/duplex/realtime_input.py#L30-L60", "realtime_input.py")}<br/>{gh_blob("vllm_omni/entrypoints/duplex/session_attachment.py#L80-L240", "session_attachment.py")}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="ack-contracts" class="panel" aria-labelledby="ack-title">
      <h2 id="ack-title">会话身份（DuplexFence）与四大确认契约</h2>
      <p>并发流式输入、多阶段异步流水线与打断交错，依赖清晰的身份围栏与四条正交确认通道来消除客户端乱序歧义。</p>
      <div class="contract-grid">
        <div class="contract-card">
          <h3>1. DuplexFence 身份围栏 <span class="badge badge-teal">contracts.py</span></h3>
          <p><code>DuplexFence(session_id, epoch, turn_id)</code> 为不可变三元组，用于派生确定性阶段请求 ID（<code>duplex-s.&lt;b64url&gt;.e.&lt;epoch&gt;.r.&lt;role&gt;</code>）与临时轮次 ID（<code>stage&#123;N&#125;-turn&#123;T&#125;</code>）。</p>
          <ul>
            <li>驻留打断保留 <code>epoch</code>，经 Stage 0 确认后推进 <code>model_turn_id</code>；下游以 <code>(epoch, turn_id)</code> 丢弃旧轮 codec。</li>
            <li>显式 <code>input.cancel</code> 或托管模型 Barge-In 递增 <code>epoch</code>，拦截器直接丢弃旧 epoch 迟到输出。</li>
          </ul>
          <p class="sources">{gh_blob("vllm_omni/engine/duplex/contracts.py#L25-L30", "DuplexFence")} · {gh_blob("vllm_omni/engine/duplex/contracts.py#L198-L207", "请求 ID 派生")}</p>
        </div>

        <div class="contract-card">
          <h3>2. Commit 处理确认 <span class="badge badge-blue">MiniCPM 推荐</span></h3>
          <p>声明 <code>supports_input_processing_ack=True</code> 的模型解决“排队导致旧 listen 先于新 commit 返回”的问题：</p>
          <ul>
            <li><code>input_audio_buffer.committed</code> 携带 <code>item_id</code>、<code>epoch</code> 及 <code>processing_required=true</code>（真正触发模型推理的提交）。</li>
            <li>Stage 0 段末发出 <code>duplex.input.processed</code>，以 <code>(item_id, epoch)</code> 精确匹配；<code>model_listen=false</code> 时结合 <code>response_id</code> 或 <code>(epoch, model_turn_id)</code> 追踪至 <code>response.done</code>。</li>
          </ul>
          <p class="sources">{gh_blob("vllm_omni/engine/duplex/session/helpers.py#L236-L255", "commit 标志")} · {gh_blob("vllm_omni/engine/duplex/session/runner.py#L1158-L1195", "runner 确认逻辑")}</p>
        </div>

        <div class="contract-card">
          <h3>3. Input Clock 确定性推进 <span class="badge badge-purple">clock=&quot;input&quot;</span></h3>
          <p>建会话时通过 <code>extra_body.clock=&quot;input&quot;</code> 锁定：停发不补静音，服务端按单调 <code>input_index</code> 严格有序发出 <code>input_audio_buffer.processed</code>。</p>
          <ul>
            <li>默认超时：流水线无进展 <strong>15 s</strong>（<code>input_clock_unit_timeout_s</code>）、单 unit 最大存活 <strong>60 s</strong>（<code>input_clock_unit_max_s</code>）。</li>
            <li>三阶段说话 unit 需等 Talker 段末且 Code2Wav 发出 <code>tts_is_last_chunk</code>；Thinker-only 在 Stage 0 段末确认；单 epoch 乱序事件缓存上限 <strong>256</strong>。</li>
          </ul>
          <p class="sources">{gh_blob("vllm_omni/engine/duplex/session/input_clock.py#L101-L125", "配置与上限")} · {gh_blob("vllm_omni/engine/duplex/session/input_clock.py#L994-L1006", "按序确认")}</p>
        </div>

        <div class="contract-card">
          <h3>4. 播放进度与历史截断 <span class="badge badge-amber">playback.ack</span></h3>
          <p><code>DuplexEngineSession</code> 同时跟踪输出生成完成与客户端实际播放位置（两者可任意顺序到达）：</p>
          <ul>
            <li><code>playback.ack(played_ms, truncate)</code> 与 <code>conversation.item.truncate</code> 必须指向具音频溯源的回复，否则返回 <code>playback_item_not_found</code> / <code>unsupported_operation</code>。</li>
            <li><code>ack_only</code> 策略下结合 <code>HistoryCalibration</code>（160 ms 安全边际、ASR 公共前缀或 Token-Rate <code>offset_mapping</code>）截断未听文本；<strong>注意：无法回滚驻留 Stage 0 KV</strong>。</li>
          </ul>
          <p class="sources">{gh_blob("vllm_omni/engine/duplex/session/playback_ledger.py#L22-L138", "playback_ledger.py")} · {gh_blob("vllm_omni/engine/duplex/session/history_calibration.py#L30-L160", "history_calibration.py")}</p>
        </div>
      </div>
    </section>

    <section id="spi" class="panel" aria-labelledby="spi-title">
      <h2 id="spi-title">DuplexModelPlugin SPI 与 DuplexCapabilities（47 项能力）</h2>
      <p>所有 10 族全双工模型均通过 <code>DuplexModelPlugin</code> 抽象基类接入：<strong>7 个必选 <code>@abstractmethod</code></strong> 覆盖最简闭环，<strong>50+ 可选 Hook</strong> 按能力声明按需覆盖。</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="SPI 必选与可选 Hook">
        <table class="wide">
          <thead><tr><th scope="col">方法 / Hook 分组</th><th scope="col">核心接口</th><th scope="col">职责与调用方</th><th scope="col">源码位置</th></tr></thead>
          <tbody>
            <tr>
              <th scope="row"><span class="badge badge-teal">7 个必选方法</span></th>
              <td><code>configure_sampling_params</code>、<code>plan_append</code>、<code>decide_output</code>、<code>create_session_state</code>、<code>capabilities</code>、<code>prepare_runtime_config</code>、<code>runtime_config_for_update</code></td>
              <td>采样参数构造、输入占位与负载规划、Stage 输出分流、会话私有态与 PCM 缓冲区创建、能力声明、运行配置初始化与热更新</td>
              <td>{gh_blob("vllm_omni/engine/duplex/plugin.py#L733-L1118", "plugin.py:733–1118")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-blue">拓扑与流水线控制</span></th>
              <td><code>configure_pipeline</code>、<code>configure_resolved_stages</code>、<code>configure_async_chunk</code>、<code>resumable_downstream_stage_ids</code>、<code>prewarms_downstream_stages</code>、<code>plan_partial_stage_output</code></td>
              <td>启动期管线/阶段修正、下游驻留与预热声明、句级流式 TTS（JoyAI）与并发轮次提前释放（Aura）</td>
              <td>{gh_blob("vllm_omni/engine/duplex/plugin.py#L606-L958", "plugin.py:606–958")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-amber">打断、续推与输入时钟</span></th>
              <td><code>interruption_payload</code>、<code>silence_unit_payload</code>、<code>unit_decision</code>、<code>unit_output_complete</code>、<code>action_capture_stage_ids</code></td>
              <td>驻留控制 unit 构造（仅 MiniCPM 非空）、默认时钟补静音、输入时钟完成判定、RL ActionCapture 采集阶段声明</td>
              <td>{gh_blob("vllm_omni/engine/duplex/plugin.py#L665-L718", "plugin.py:665–718")}<br/>{gh_blob("vllm_omni/engine/duplex/plugin.py#L969-L1015", "plugin.py:969–1015")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-purple">历史、校准与后台摘要</span></th>
              <td><code>history_calibrator</code>、<code>bind_history_context</code>、<code>context_view_policy</code>、<code>on_history_item_deleted</code>、<code>auxiliary_policy</code>、<code>prepare_auxiliary_request</code>、<code>apply_auxiliary_result</code></td>
              <td>Qwen3 / JoyAI 历史重编码、ASR/Token-Rate 校准、L1 媒体淘汰视图、后台增量摘要与前台抢占</td>
              <td>{gh_blob("vllm_omni/engine/duplex/plugin.py#L547-L818", "plugin.py:547–818")}</td>
            </tr>
            <tr>
              <th scope="row"><span class="badge badge-gray">工具调用与委派生命周期</span></th>
              <td><code>parse_function_call</code>、<code>runtime_config_for_function_output</code>、<code>note_published_function_call</code>、<code>bind_inflight_response</code>、<code>runtime_config_after_response</code>、<code>retire_pending_function_output</code></td>
              <td>Qwen3 <code>declared</code> 锚点拼接、Nemotron fast-path 工具、JoyAI/Venus/Sage <code>delegate_only</code> 委派注入与取消回滚</td>
              <td>{gh_blob("vllm_omni/engine/duplex/plugin.py#L1144-L1350", "plugin.py:1144–1350")}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <h3>DuplexCapabilities 能力维度分组（47 项）</h3>
      <p>框架拒绝硬编码模型名，而是由 <code>DuplexCapabilities</code> 驱动全部控制流分支：{gh_blob("vllm_omni/engine/duplex/config.py#L115-L296", "config.py:115–296")}。</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="能力分组">
        <table>
          <thead><tr><th scope="col">能力组</th><th scope="col">代表字段</th><th scope="col">对框架行为的决定作用</th></tr></thead>
          <tbody>
            <tr><th scope="row">模态与端口</th><td><code>supported_output_modalities</code>、<code>required/optional_input_modalities</code>、<code>emits_audio</code>、<code>supports_image_input</code>、<code>supports_text_only_turn</code>、<code>supports_chat_completions</code></td><td>控制音频编码、视觉帧接收、Thinker-only 纯文本直出与 <code>/v1/chat/completions</code> 挂载</td></tr>
            <tr><th scope="row">轮次与交互</th><td><code>supports_model_native_turn_policy</code>、<code>supports_turn_commit_only</code>、<code>supports_client_commit</code>、<code>supports_input_processing_ack</code>、<code>supports_barge_in</code>、<code>supports_audio_truncate</code></td><td>切换自动响应 vs 托管轮次、开启 VAD/SmartTurn、决定是否支持 <code>item.truncate</code> 与 commit 确认</td></tr>
            <tr><th scope="row">KV 与阶段执行</th><td><code>supports_core_resumable_request</code>、<code>supports_stage_resumption</code>、<code>supports_reencode_context</code>、<code>supports_concurrent_turn_requests</code>、<code>requires_model_runner_kv</code>、<code>supports_kv_lease</code>（当前全为 False）</td><td>决定复用驻留请求还是每轮重建、打断走驻留控制还是换 Epoch、是否启用并发排空阶段</td></tr>
            <tr><th scope="row">多会话、工具与 RL</th><td><code>supports_multi_session</code>、<code>supports_session_resume</code>、<code>tool_mode</code>、<code>function_call_output_continuation</code>、<code>supports_session_stats</code>、<code>supports_action_capture</code></td><td>多前端准入判定、断线日志开启、工具回填续答模式与 RFC #10536 动作轨迹门禁</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="deploy-contract" class="panel" aria-labelledby="deploy-title">
      <h2 id="deploy-title">部署 YAML 与能力派生契约</h2>
      <p>部署解析在 <code>configure_pipeline</code> 后经由 <code>plugin.deployment_capabilities()</code> 二次收敛能力声明，确保客户端在 <code>session.created</code> 看到的即实际拓扑能力。</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="部署契约要点">
        <table>
          <thead><tr><th scope="col">配置项</th><th scope="col">作用域与默认值</th><th scope="col">生效语义</th></tr></thead>
          <tbody>
            <tr><th scope="row"><code>session_mode</code></th><td>顶层 YAML（<code>duplex</code> / <code>turn</code>）</td><td><code>duplex</code> 实例化 <code>DuplexOmni</code>；<code>turn</code> + <code>live_session_config</code> 挂载 <code>/v1/live/sessions</code></td></tr>
            <tr><th scope="row"><code>pipeline</code></th><td>如 <code>minicpmo_4_5_thinker_only</code></td><td>单 Stage 文本终态拓扑自动剥离 <code>emits_audio</code>、<code>supports_playback_ack</code>、<code>supports_audio_truncate</code> 与音频校准</td></tr>
            <tr><th scope="row"><code>duplex_session.max_sessions</code></th><td>默认 <code>1</code>（<code>stage_config.py:842</code>）</td><td>会话准入硬上限；MiniCPM 设 <code>16</code>，Qwen3 缺省为 <code>1</code>，Haru-122B 可达 <code>128</code></td></tr>
            <tr><th scope="row"><code>duplex_session.replica_policy</code></th><td><code>fixed</code> / <code>least_sessions</code></td><td><code>least_sessions</code> 启用 <code>DuplexReplicaPlacement</code> 完整副本组评分与亲和绑定</td></tr>
            <tr><th scope="row"><code>duplex_session.model_custom_options</code></th><td>服务端独占（不接受客户端覆盖）</td><td>承载 Qwen3 <code>history_policy</code> / <code>history_asr_url</code> / <code>history_ms_per_token</code> 等受控策略</td></tr>
            <tr><th scope="row"><code>duplex_session.allow_action_capture</code></th><td>默认 <code>true</code>（<code>stage_config.py:893</code>）</td><td>部署级一票否决开关，与插件 <code>supports_action_capture</code> 取逻辑与</td></tr>
          </tbody>
        </table>
      </div>
      <p class="evidence-links">{gh_blob("vllm_omni/config/stage_config.py#L830-L898", "DuplexSessionRuntimeConfig")} · {gh_blob("vllm_omni/engine/duplex/plugin.py#L614-L636", "deployment_capabilities")} · {gh_blob("vllm_omni/engine/duplex/config.py#L319-L338", "统计与 ActionCapture 门控")}</p>
    </section>

    <section id="errors" class="panel" aria-labelledby="errors-title">
      <h2 id="errors-title">公开错误码分类（77 内部码 + 5 握手/恢复码）</h2>
      <p>全部内部错误由 {gh_blob("vllm_omni/protocol/duplex/errors.py#L27-L109", "REALTIME_ERROR_TYPES_BY_CODE")} 映射至 OpenAI 三类错误桶；握手与恢复校验位于 {gh_blob("vllm_omni/entrypoints/duplex/serving.py#L302-L335", "serving.py:302–335")}。</p>

      <div class="err-group">
        <h3>请求校验与协议类（<code>invalid_request_error</code> · 通常请求级可恢复）</h3>
        <div class="err-tags">
          <code>invalid_json</code><code>event_too_large</code><code>unknown_event</code><code>bad_event</code><code>unsupported_operation</code><code>text_only_turn_unsupported</code><code>ref_audio_required</code><code>input_capacity_exceeded</code><code>playback_item_mismatch</code><code>playback_item_not_found</code><code>playback_ack_too_late</code><code>tools_unsupported</code><code>too_many_tools</code><code>invalid_seed</code><code>invalid_action_capture</code><code>action_capture_unsupported</code><code>action_capture_update_unsupported</code><code>invalid_session_resume</code><code>invalid_resume_token</code><code>unsupported_session_resume</code><code>multi_api_duplex_unsupported</code>
        </div>
      </div>

      <div class="err-group">
        <h3>背压、容量与租约类（<code>rate_limit_error</code> / <code>server_error</code> · 部分会话级致命）</h3>
        <div class="err-tags">
          <code>resource_exhausted</code><code>input_backpressure</code><code>output_backpressure</code><code>replica_unavailable</code><code>session_resume_expired</code><code>session_resume_conflict</code><code>context_length_exceeded</code><code>action_capture_retention_overflow</code>
        </div>
      </div>

      <div class="err-group">
        <h3>运行时、阶段与工具结算类（<code>server_error</code> · 含动作采集致命校验）</h3>
        <div class="err-tags">
          <code>config_timeout</code><code>engine_error</code><code>runtime_append_failed</code><code>runtime_data_plane_unterminated_unit</code><code>action_capture_invalid</code><code>action_capture_not_retained</code><code>action_capture_session_open</code><code>tool_result_timeout</code><code>tool_call_registration_failed</code><code>tool_call_settlement_failed</code><code>tool_result_retirement_failed</code><code>server_vad_unavailable</code><code>semantic_vad_unavailable</code>
        </div>
      </div>
    </section>

    <section id="sdk-cli" class="panel" aria-labelledby="sdk-cli-title">
      <h2 id="sdk-cli-title">按用途找启动命令与 Python SDK</h2>
      <div class="table-scroll" tabindex="0" role="region" aria-label="CLI 与 Python SDK 用法">
        <table class="wide">
          <thead><tr><th scope="col">使用场景</th><th scope="col">推荐入口 / 命令</th><th scope="col">关键说明</th></tr></thead>
          <tbody>
            <tr>
              <th scope="row">单卡 MiniCPM-o 4.5 全双工服务</th>
              <td><code>vllm-omni serve &lt;model&gt; --deploy-config vllm_omni/deploy/minicpmo_4_5.yaml</code></td>
              <td>默认单卡 CUDA MPS + K25 Talker + 2 副本 Code2Wav；H200 换 <code>minicpmo_4_5_duplex_h200.yaml</code>；纯文本换 <code>minicpmo_4_5_duplex_thinker_only.yaml</code></td>
            </tr>
            <tr>
              <th scope="row">双卡 Qwen3-Omni 托管全双工</th>
              <td><code>vllm-omni serve &lt;model&gt; --deploy-config vllm_omni/deploy/qwen3_omni_duplex.yaml</code></td>
              <td>默认 <code>max_sessions=1</code>、<code>history_policy=full_history</code>；客户端通过 <code>session.update</code> 启用 <code>server_vad</code> 或 <code>semantic_vad</code></td>
            </tr>
            <tr>
              <th scope="row">隔离前端 GIL（独立编排子进程）</th>
              <td>追加 <code>--duplex-engine-backend-as-process</code></td>
              <td>启用 <code>ProcessDuplexEngineClient</code>；仅限 POSIX，关闭 <code>/v1/chat/completions</code> 与 <code>collect_action_records</code></td>
            </tr>
            <tr>
              <th scope="row">OpenAI Live 轻量会话服务</th>
              <td><code>vllm-omni serve &lt;model&gt; --deploy-config vllm_omni/deploy/minicpmo_4_5_live.yaml</code></td>
              <td>暴露 <code>/v1/live/sessions</code>，配合 {gh_blob("vllm_omni/clients/live.py#L57-L140", "LiveClient")} 使用</td>
            </tr>
            <tr>
              <th scope="row">Python 远程 WS 客户端</th>
              <td>{gh_blob("vllm_omni/clients/duplex.py#L657-L1240", "DuplexClient")} + {gh_blob("vllm_omni/clients/minicpmo_4_5.py", "minicpmo_4_5 预设")}</td>
              <td>内置 <code>stream_pcm</code>（200ms 切片 + 1000ms 帧对齐）、<code>ReconnectPolicy</code>、<code>ack_playback</code> 与 <code>get_session_stats</code></td>
            </tr>
            <tr>
              <th scope="row">进程内嵌入式 / RL 轨迹采集</th>
              <td>{gh_blob("vllm_omni/clients/inline_duplex.py#L44-L145", "InlineDuplexClient")} 或 {gh_blob("vllm_omni/entrypoints/duplex_omni.py#L422-L520", "DuplexOmni.open_session")}</td>
              <td>零网络开销；会话关闭后调用 <code>DuplexOmni.collect_action_records(session_id)</code> 获取 RFC #10536 策略轨迹</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>"""

    return wrap_page(
        title="vLLM-Omni 全双工 · 接口契约",
        screen="interfaces",
        extra_css=INTERFACES_CSS,
        main_html=main_html,
    )
