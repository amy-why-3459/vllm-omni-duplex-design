"""Generator for problems.html (架构评审)."""

from __future__ import annotations

from .chrome import AUDIT_DATE, REV_SHORT, gh_blob, gh_commit, wrap_page

PROBLEMS_CSS = """
.u-review-links a { gap: 7px; }
.u-review-links a span { font-size: 12px; font-weight: 500; color: #5b747e; }
.issue-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
main .issue { padding: 20px 22px; display: flex; flex-direction: column; }
.issue header { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.issue h3 { font-size: 16.5px; line-height: 1.45; color: #10323a; flex: 1; min-width: 200px; }
.issue p { font-size: 14px; line-height: 1.78; margin-top: 10px; color: #324e58; }
.issue .rec { padding: 10px 12px; border-radius: 10px; background: #f3faf7; border: 1px solid #d5ebe3; margin-top: 11px; font-size: 13.6px; color: #174942; }
.issue .rec strong { color: #0a584c; }
.issue .sources { margin-top: auto; padding-top: 12px; }
.status { border-radius: 8px; padding: 3px 9px; font-size: 12px; font-weight: 620; white-space: nowrap; }
.status-high { background: #fde9e5; color: #9c2f1f; }
.status-med { background: #fff0d9; color: #8c4b12; }
.status-debt { background: #ece9fc; color: #543a8c; }
.section-sub { font-size: 14px; color: var(--muted); margin: -4px 0 14px; }
@media (max-width: 880px) {
  .issue-grid { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 520px) {
  .u-review-links a span { display: none; }
}
"""


def build_problems_html() -> str:
    main_html = f"""    <div class="intro">
      <div>
        <h1>架构评审</h1>
        <p class="u-sub">基于上游源码实测核验的 8 项核心架构风险（P1–P8）、复现证据与演进建议，以及文档与实现漂移清单。</p>
      </div>
      <p class="baseline">代码核对 <a href="{gh_commit()}" target="_blank" rel="noopener noreferrer"><code>{REV_SHORT}</code></a> · <time datetime="{AUDIT_DATE}">{AUDIT_DATE}</time></p>
    </div>

    <nav class="jump-links u-review-links" aria-label="评审专题">
      <a href="#core-risks">扩展与一致性风险 <span>P1–P4</span></a>
      <a href="#runtime-health">运行态与代码健康 <span>P5–P8</span></a>
      <a href="#contract-drift">契约与文档漂移 <span>7 项核对</span></a>
    </nav>

    <section id="core-risks" aria-labelledby="core-risks-title">
      <h2 id="core-risks-title" class="section-title">扩展与状态一致性风险（P1–P4）</h2>
      <p class="section-sub">直接制约多卡多前端水平扩展、双栈演进、打断后语义一致性与长会话可靠性的架构级瓶颈。</p>
      <div class="issue-grid">
        <article class="issue" id="p1">
          <header>
            <h3>P1 · 多前端水平扩展受阻：7/10 模型被拒绝接入</h3>
            <span class="status status-high">高优先 · 扩展上限</span>
          </header>
          <p><code>_reject_multi_api_duplex</code> 在 <code>api_server_count &gt; 1</code> 时，要求<strong>同时满足</strong> <code>replica_policy == &quot;least_sessions&quot;</code> 且 <code>supports_session_resume is False</code>，否则以 <code>multi_api_duplex_unsupported</code>（WS 1008）拒绝。由于 MiniCPM-o 4.5、Qwen3-Omni、Aura、JoyAI、Nemotron、Venus、Sage 全部开启断线恢复，<strong>仅 PersonaPlex / Haru / Magenta 支持多前端</strong>。</p>
          <p>即便对这 3 族模型，<code>DuplexReplicaPlacement</code> 也禁止多前端下的多阶段隐式笛卡尔积（必须显式配不相交 <code>replica_groups</code>），按 <code>group_id % frontend_count</code> 静态切分容量、缺乏跨前端 Warmup 屏障，且内核 <code>SO_REUSEPORT</code> 对容量无感知，会把新连接路由至满载前端导致伪 <code>resource_exhausted</code>；CLI 还禁止多前端与分布式 stage 参数同用。</p>
          <div class="rec"><strong>建议：</strong>将会话恢复路由表（<code>session_id → owner_frontend</code>）与轻量化 Replay Journal 外置或由前端 L7 粘性路由转发，解除 <code>supports_session_resume</code> 与多前端的互斥；用健康/剩余容量探针替代盲目 <code>SO_REUSEPORT</code>。</div>
          <p class="sources">
            {gh_blob("vllm_omni/entrypoints/openai/api_server.py#L2212-L2238", "多前端门禁")} ·
            {gh_blob("vllm_omni/engine/duplex/replica_placement.py#L71-L185", "静态组切分")} ·
            {gh_blob("vllm_omni/entrypoints/cli/serve.py#L291-L318", "CLI 分布式互斥")} ·
            {gh_blob("docs/design/fullduplex.md#L1428-L1451", "已知限制说明")}
          </p>
        </article>

        <article class="issue" id="p2">
          <header>
            <h3>P2 · 双全双工服务栈割裂（<code>/v1/realtime</code> vs <code>/v1/live/sessions</code>）</h3>
            <span class="status status-high">高优先 · 架构分裂</span>
          </header>
          <p><code>api_server.py</code> 在 <code>DuplexOmni</code> 分支于 <code>L1154</code> 提前返回，直接跳过 <code>init_live_app_state</code>（<code>L1332</code>）。同一部署无法同时服务 <code>/v1/realtime</code> 与 <code>/v1/live/sessions</code>。</p>
          <p>MiniCPM-o 4.5 与 PersonaPlex 因此各自维护两套几乎并行的流式处理栈（<code>duplex/*</code> vs <code>live/*</code>、独立 YAML <code>*_live.yaml</code>、独立客户端 <code>DuplexClient</code> vs <code>LiveClient</code> 及阶段输入处理器分支）。Live 栈缺失 <code>DuplexReplicaPlacement</code>、断线恢复、Barge-In 与 ActionCapture，强制 <code>api_server_count=1</code>，并在非裁剪模型 <code>max_model_len</code> 容不下 <code>session_lifetime_s</code> 时直接拒绝启动。</p>
          <div class="rec"><strong>建议：</strong>将 <code>/v1/live/sessions</code> 降级为 <code>DuplexOmni</code> 上的轻量协议适配层（参考 <a href="./decision.html#adr-05">ADR-05</a>），复用同一套副本编排、Stage 0 编码器与模型插件，消除双份处理器维护成本。</div>
          <p class="sources">
            {gh_blob("vllm_omni/entrypoints/openai/api_server.py#L1152-L1154", "DuplexOmni 提前返回")} ·
            {gh_blob("vllm_omni/entrypoints/openai/api_server.py#L1332", "Live 初始化分支")} ·
            {gh_blob("vllm_omni/entrypoints/openai/live/serving.py#L36-L75", "Live 单前端与长度校验")} ·
            {gh_blob("vllm_omni/deploy/minicpmo_4_5_live.yaml#L1-L60", "MiniCPM Live YAML")}
          </p>
        </article>

        <article class="issue" id="p3">
          <header>
            <h3>P3 · KV Cache 与播放历史漂移，且零模型实现 KV 回滚</h3>
            <span class="status status-high">语义一致性 · 架构缺口</span>
          </header>
          <p>全部 10 族模型插件中，<code>supports_kv_lease</code>、<code>supports_core_kv_lease</code> 与 <code>supports_rollback_to_checkpoint</code> 均为 <code>False</code>。</p>
          <p>MiniCPM-o 4.5 走驻留打断时，<code>_cancel_active_response(..., preserve_request=True)</code> 将协议层历史截断到 <code>committed_ms</code>，但 Stage 0 KV 中仍保留模型已生成却<strong>从未播给用户</strong>的全部 token，导致模型后续追问仍“记得”用户没听见的话。同时，<code>basic</code> 零拷贝页对齐压缩将 sink 向上对齐到 <code>block_size</code>，会令最旧被淘汰 unit 的尾部最多 <code>block_size - 1</code> 个 token（昇腾 NPU 上可达 127 个）残留在 sink 页并强制禁用 prefix caching；而 Qwen3-Omni 在 1000 ms 校准超时或 4 条/8 MiB 音频缓冲过期后会保守清空半句历史。</p>
          <div class="rec"><strong>建议：</strong>在 <code>window_kv.py</code> 引入 unit 边界 KV 检查点回退（裁剪未播出的解码尾页，复用现有块表释放能力），打通 <code>playback.ack</code> → KV 截断闭环；对 NPU 大 block 场景支持 sub-block 掩码或可配置触发水位。</div>
          <p class="sources">
            {gh_blob("vllm_omni/engine/duplex/config.py#L142-L145", "KV 回滚默认 False")} ·
            {gh_blob("vllm_omni/engine/duplex/session/runner.py#L3089-L3170", "驻留打断截断历史不回滚 KV")} ·
            {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_plan.py#L45-L58", "Sink 页对齐")} ·
            {gh_blob("vllm_omni/engine/duplex/session/history_calibration.py#L48-L90", "1000ms 校准预算")}
          </p>
        </article>

        <article class="issue" id="p4">
          <header>
            <h3>P4 · 跨 Epoch 窗口交接与 InputClock 乱序存在硬断崖</h3>
            <span class="status status-med">可靠性边界 · 已核实</span>
          </header>
          <p>MiniCPM-o 4.5 换 Epoch 恢复时，只有本地受管副本（<code>client.resources.engine_manager is not None</code>）才持有持久窗口所有权；<strong>独立/远端 Stage 0 副本</strong>退化为短暂交接池（<code>CARRIED_WINDOW_OFFER_TTL_S = 10.0</code>、<code>CARRIED_WINDOW_MAX_SESSIONS = 32</code>），超时或高并发打断竞争时直接 <code>drop</code> 整个对话上下文（Sage 更是直接设置 <code>session_window_replay: False</code>）。</p>
          <p>此外，<code>InputClock</code> 单 epoch 最多暂存 <code>_MAX_HELD_PROGRESS = 256</code> 条乱序下游进度事件，一旦超限会清空全部暂存并停止该 epoch 的乱序缓存，导致后续 unit 卡死直至 15s/60s 超时；<code>SessionActionLedger</code> 封存溢出至 Manager 后到达的迟到动作步骤会被记为 <code>dropped_stragglers</code> 丢弃。</p>
          <div class="rec"><strong>建议：</strong>为远端 Stage 0 副本补齐显式 Lease/Heartbeat 续租的窗口所有权协议；将 <code>InputClock</code> 256 断崖改为按 <code>unit_id</code> 有界滑动窗口并上报明确错误码，避免静默拖到 60s 超时。</div>
          <p class="sources">
            {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_plan.py#L75-L78", "10s / 32 窗口上限")} ·
            {gh_blob("vllm_omni/engine/duplex_orchestrator.py#L846-L865", "仅本地副本持久持有")} ·
            {gh_blob("vllm_omni/engine/duplex/session/input_clock.py#L123", "_MAX_HELD_PROGRESS=256")} ·
            {gh_blob("vllm_omni/engine/duplex/session/action_ledger.py#L338-L407", "Straggler 丢弃")}
          </p>
        </article>
      </div>
    </section>

    <section id="runtime-health" aria-labelledby="runtime-health-title">
      <h2 id="runtime-health-title" class="section-title">运行态可靠性与代码健康度（P5–P8）</h2>
      <p class="section-sub">背压语义、进程/副本故障半径、文档漂移与单文件复杂度审查。</p>
      <div class="issue-grid">
        <article class="issue" id="p5">
          <header>
            <h3>P5 · 内部无界 Mailbox 与会话级致命输出背压</h3>
            <span class="status status-med">稳定性风险 · 未调优</span>
          </header>
          <p><code>DuplexSessionRunner._mailbox</code> 是<strong>无界 <code>asyncio.Queue()</code></strong>，全部生产者以 <code>put_nowait</code> 投递；虽然 <code>manager.py</code> 限制客户端输入字节/轮次，但原始 <code>StageOutput</code>、<code>StageProgress</code> 与内部信号毫无队列上限。</p>
          <p>另一端，面向客户端的 <code>DuplexOutputBuffer</code>（默认 <strong>2 MiB / 512 事件</strong>）在设计文档中被明确标注为“尚未性能调优”，且一旦溢出即触发<strong>会话级致命关闭</strong>（无单轮降级）；<code>DuplexEventJournal</code> 超过 8 MiB 也直接触发不可恢复的 <code>session.resync_required</code>；高负载下 <code>_submit_command</code> 会在线程池阻塞最多 30 s，<code>_wait_for_closing_slot</code> 可阻塞新会话建连 15 s。</p>
          <div class="rec"><strong>建议：</strong>为原始阶段输出建立显式水位与背压指标（暴露于 <code>session.stats</code>），在慢消费者场景下支持优先丢弃旧轮/可取消响应而非直接击杀整条长会话。</div>
          <p class="sources">
            {gh_blob("vllm_omni/engine/duplex/session/runner.py#L291-L292", "无界 Mailbox")} ·
            {gh_blob("vllm_omni/engine/duplex/delivery.py#L61-L155", "DuplexOutputBuffer")} ·
            {gh_blob("docs/design/fullduplex.md#L1263-L1291", "未调优与无界说明")} ·
            {gh_blob("vllm_omni/engine/duplex_omni_engine.py#L63-L64", "60s/30s 超时常量")}
          </p>
        </article>

        <article class="issue" id="p6">
          <header>
            <h3>P6 · 进程模式能力缺失、副本连坐与 SHM 广播唤醒</h3>
            <span class="status status-med">运维与性能 · 实测核实</span>
          </header>
          <p><code>ProcessDuplexEngineClient</code> 仅支持 POSIX，禁用 <code>/v1/chat/completions</code> 与 <code>collect_action_records</code>，增加双层缓冲与 MsgPack 序列化，且无法撤回在 IPC 失效通知到达前已发往前端的旧音频帧。</p>
          <p>多副本运行态下：拓扑在启动后固化（无弹性扩缩或副本自愈）；单副本宕机会直接关闭绑定其上的<strong>所有会话含空闲会话</strong>；全部副本组启动失败时 <code>api_server.py</code> 仅打 warning 而 <code>/health</code> 仍无感知；<code>SharedMemoryConnector._wake_receiver</code> 通过 <code>glob</code> 唤醒目标阶段<strong>全部副本的 FIFO</strong>，造成多副本场景下的惊群唤醒；私有 <code>CudaMPSServer</code> 异常退出存在孤儿进程风险。</p>
          <div class="rec"><strong>建议：</strong>让 <code>_wake_receiver</code> 按目标 <code>replica_id</code> 定向写入对应 FIFO；在 <code>/health</code> 纳入 <code>duplex_frontend_group_count &gt; 0</code> 探针；为 <code>ProcessDuplexEngineClient</code> 补齐流式 ActionCapture 通道。</div>
          <p class="sources">
            {gh_blob("vllm_omni/engine/duplex/process_engine.py#L408-L450", "ProcessEngine 限制")} ·
            {gh_blob("vllm_omni/engine/duplex_orchestrator.py#L195-L246", "副本摘除关闭全量会话")} ·
            {gh_blob("vllm_omni/distributed/omni_connectors/connectors/shm_connector.py#L255-L280", "SHM FIFO 广播唤醒")} ·
            {gh_blob("vllm_omni/engine/cuda_mps.py#L46-L93", "私有 CUDA MPS 生命周期")}
          </p>
        </article>

        <article class="issue" id="p7">
          <header>
            <h3>P7 · 能力继承泄漏与公开文档契约漂移</h3>
            <span class="status status-debt">契约准确度 · 易修复</span>
          </header>
          <p><strong>能力继承泄漏：</strong><code>RealtimeVenusDuplexPlugin</code> 与 <code>SageInteractionDuplexPlugin</code> 直接复用 <code>minicpmo45_native_capabilities(...)</code>，在 PR #11663 为 MiniCPM 打开 <code>supports_action_capture=True</code> 后未显式覆写为 <code>False</code>，导致二者对外误宣称支持 ActionCapture 却无对应采集实现与单测。</p>
          <p><strong>文档与提示漂移：</strong><code>realtime_duplex_api.md</code> 仍宣称“仅 MiniCPM 消费相机帧、仅 Nemotron 支持工具调用”，而实际代码已有 5 族模型支持视频、6 族支持工具/委派；<code>protocol/duplex/commands.py</code> 注释写 18 条命令但实际列出 19 条；非 duplex 服务访问 <code>/v1/realtime?duplex=1</code> 返回过时文案 <code>&quot;VAD realtime is not enabled&quot;</code>。</p>
          <div class="rec"><strong>建议：</strong>在 <code>RealtimeVenusDuplexPlugin</code> 与 <code>SageInteractionDuplexPlugin</code> 显式设 <code>supports_action_capture=False</code>；引入自动化脚本从 10 个插件类生成能力矩阵并校验文档同步。</div>
          <p class="sources">
            {gh_blob("vllm_omni/model_executor/models/realtime_venus/duplex.py#L125-L131", "Venus 继承能力")} ·
            {gh_blob("vllm_omni/model_executor/models/sage_interaction/duplex/plugin.py#L247-L254", "Sage 继承能力")} ·
            {gh_blob("docs/serving/realtime_duplex_api.md#L2894-L2898", "过期文档声明")} ·
            {gh_blob("vllm_omni/entrypoints/openai/api_server.py#L2143", "过时错误提示")}
          </p>
        </article>

        <article class="issue" id="p8">
          <header>
            <h3>P8 · 会话层单体膨胀（12,292 LOC）与 55+ Hook SPI 耦合</h3>
            <span class="status status-debt">可维护性 · 演进债务</span>
          </header>
          <p>会话核心 5 个文件合计 <strong>12,292 行</strong>：<code>runner.py</code>（4,028 行）、<code>model_channel.py</code>（2,625 行）、<code>engine_session.py</code>（2,449 行）、<code>realtime_events.py</code>（1,717 行）、<code>manager.py</code>（1,473 行）。大量针对特定范式（如 MiniCPM 驻留控制、Qwen 工具轮次锚点、Aura 并发排空、JoyAI 句级 TTS）的逻辑通过特判与钩子回流至中心协调器。</p>
          <p><code>DuplexModelPlugin</code> 单基类暴露 <strong>55+ 可选 Hook</strong>，把数据面投影、历史压缩、校准、工具结算、动作采样与阶段拓扑揉在同一接口中；配置类还残留已明确标注不再读取的历史字段（<code>completed_append_cache_size</code>）。</p>
          <div class="rec"><strong>建议：</strong>按 <a href="./decision.html#adr-06">ADR-06</a> 将 <code>DuplexModelPlugin</code> 拆为 4 个正交可选 Trait（<code>ResumableUnitTrait</code>、<code>HistoryPolicyTrait</code>、<code>ToolLifecycleTrait</code>、<code>ActionCaptureTrait</code>），并按状态机边界切分 <code>runner.py</code>。</div>
          <p class="sources">
            {gh_blob("vllm_omni/engine/duplex/session/runner.py#L1-L60", "runner.py (4,028 L)")} ·
            {gh_blob("vllm_omni/engine/duplex/session/model_channel.py#L1-L60", "model_channel.py (2,625 L)")} ·
            {gh_blob("vllm_omni/engine/duplex/plugin.py#L538-L1370", "55+ Hook SPI")} ·
            {gh_blob("vllm_omni/config/stage_config.py#L853-L859", "冗余配置字段")}
          </p>
        </article>
      </div>
    </section>

    <section id="contract-drift" class="panel" aria-labelledby="drift-title">
      <h2 id="drift-title">文档基线与最新实现核对（<code>68024ea4</code> / 上游文档 → <code>{REV_SHORT}</code>）</h2>
      <p>核查 <code>vllm_omni_fullduplex_qwen3_minicpm.md</code>（2026-12-08）及上游 API 文档与 <code>{REV_SHORT}</code> 实测代码的 7 处关键差异：</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="文档与实现差异表">
        <table class="wide">
          <thead><tr><th scope="col">主题</th><th scope="col">旧文档 / 12-08 基线描述</th><th scope="col"><code>{REV_SHORT}</code> 实际代码</th><th scope="col">实证链接</th></tr></thead>
          <tbody>
            <tr>
              <th scope="row">MiniCPM CUDA Talker K-step</th>
              <td><code>num_speculative_tokens: 15</code>（K=16）</td>
              <td>已升级为 <strong>K=25</strong>（<code>num_speculative_tokens: 24</code>），单步直出整块 25 帧；开启 <code>duplex_talker_nonterminal_graph</code> 与 <code>duplex_talker_backbone_graph</code>；NPU 保持 K=16</td>
              <td>{gh_blob("vllm_omni/deploy/minicpmo_4_5.yaml#L220-L239", "minicpmo_4_5.yaml:220–239")}</td>
            </tr>
            <tr>
              <th scope="row">MiniCPM 语音门控让出</th>
              <td>已开口轮次默认无条件将 listen 改写为 <code>&lt;|tts_bos|&gt;</code></td>
              <td>PR #11672 新增会话级 <code>allow_speech_interruption</code>，在 <code>is_speech=True</code> 时保留 <code>&lt;|listen|&gt;</code> 并发射 <code>duplex_speech_yield</code> 结束本轮</td>
              <td>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni.py#L2189-L2242", "minicpmo_4_5_omni.py:2189–2242")}</td>
            </tr>
            <tr>
              <th scope="row">Stage 2 副本路由与 S0 组批</th>
              <td>未配置 Stage 2 路由策略与 S0 FULL CUDA Graph</td>
              <td>Stage 2 CUDA 新增 <code>replica_routing_policy: reference</code>；Stage 0 CUDA 新增 <code>cudagraph_mode: FULL</code>、<code>ar_default_generation_min_batch_size: 4</code>、<code>renderer_num_workers: 1</code></td>
              <td>{gh_blob("vllm_omni/deploy/minicpmo_4_5.yaml#L211-L252", "minicpmo_4_5.yaml:211–252")}</td>
            </tr>
            <tr>
              <th scope="row">RL Action Capture</th>
              <td>12-08 尚未合入</td>
              <td>PR #11663 合入 RFC #10536：MiniCPM Stage 0 两阶段 fp32 截断前 logprobs + <code>SessionActionLedger</code> + <code>collect_action_records</code></td>
              <td>{gh_blob("vllm_omni/model_executor/duplex_action_capture.py#L134-L215", "duplex_action_capture.py")}</td>
            </tr>
            <tr>
              <th scope="row">OpenAI Live 会话路由</th>
              <td>仅列出 <code>/v1/realtime</code> 与 <code>/v1/duplex</code></td>
              <td>PR #9220 新增 <code>/v1/live/sessions</code>（MiniCPM-o 4.5 &amp; PersonaPlex），挂载于 <code>AsyncOmni</code> 而非 <code>DuplexOmni</code></td>
              <td>{gh_blob("vllm_omni/entrypoints/openai/live/serving.py#L24-L129", "live/serving.py")}</td>
            </tr>
            <tr>
              <th scope="row">视觉与工具支持模型数</th>
              <td>上游文档称仅 MiniCPM 支持相机帧、仅 Nemotron 支持工具</td>
              <td>实测 <strong>5 族</strong>支持视频/相机（MiniCPM/Aura/JoyAI/Venus/Sage），<strong>6 族</strong>支持工具/委派（Qwen3/Nemotron/Aura/JoyAI/Venus/Sage）</td>
              <td>{gh_blob("docs/serving/realtime_duplex_api.md#L2894-L2898", "realtime_duplex_api.md:2894–2898")}</td>
            </tr>
            <tr>
              <th scope="row">新增实时音乐立体声插件</th>
              <td>全双工仅覆盖单声道语音/视频对话</td>
              <td>PR #12178 合入 <strong>Magenta RealTime 3</strong>：首个 <strong>48 kHz 立体声双通道</strong>（<code>input_audio_channels=2</code>）、纯音频输出、40ms 单阶段锁步插件</td>
              <td>{gh_blob("vllm_omni/model_executor/models/magenta_realtime_3/duplex/plugin.py#L93-L160", "magenta_realtime_3/plugin.py")}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>"""

    return wrap_page(
        title="vLLM-Omni 全双工 · 架构评审",
        screen="problems",
        extra_css=PROBLEMS_CSS,
        main_html=main_html,
    )
