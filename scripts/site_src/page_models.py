"""Generator for models.html (模型对照 — MiniCPM-o 4.5 vs Qwen3-Omni & 10-plugin ecosystem)."""

from __future__ import annotations

from .chrome import AUDIT_DATE, REV_SHORT, gh_blob, gh_commit, wrap_page

MODELS_CSS = """
.picker { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin-bottom: 12px; }
.picker button {
  display: grid; gap: 3px; grid-template-columns: 1fr auto; align-items: center; text-align: left;
  padding: 13px 15px; background: #fff; border: 1px solid #dbe7e9; border-radius: 14px;
  color: #123e42; box-shadow: var(--s-shadow); transition: border-color .15s, background .15s, color .15s;
}
.picker small { font: 650 11.5px var(--mono); color: #5b757e; grid-column: 1 / -1; }
.picker b { font-size: 15px; }
.picker i { font-style: normal; font-size: 15px; opacity: .7; }
.picker button:hover { border-color: #2aa897; }
.picker button[aria-selected="true"] { background: #123f43; color: #fff; border-color: #123f43; box-shadow: inset 0 -4px #5bd3be; }
.picker button[aria-selected="true"] small { color: #b7eae0; }

.board {
  background-color: #113639;
  background-image: radial-gradient(#29595c 1px, transparent 1px);
  background-size: 18px 18px;
  border-radius: 18px;
  padding: 20px 22px 22px;
  color: #e9f6f4;
  box-shadow: 0 10px 30px rgba(16,45,53,.14);
}
.board-panel[hidden] { display: none; }
.board-head { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin-bottom: 14px; }
.board-head h2 { font-size: 20px; color: #ffffff; letter-spacing: -.02em; }
.board-kicker { font: 650 12px var(--mono); color: #8be5d3; letter-spacing: .06em; }
.compare-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.side-card { background: rgba(255,255,255,.97); color: #112d35; border-radius: 14px; padding: 17px 19px; border: 1px solid #d5e6e6; }
.side-card header { display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; padding-bottom: 10px; border-bottom: 1px solid #e5eff0; margin-bottom: 10px; }
.side-card h3 { font-size: 16.5px; color: #0d3a3f; }
.side-card ul { margin: 0; padding-left: 18px; font-size: 13.8px; line-height: 1.72; color: #2f4b54; }
.side-card li + li { margin-top: 6px; }
.side-card .formula { margin-top: 10px; padding: 9px 11px; border-radius: 9px; background: #f2f8f7; border: 1px solid #d6ebe5; font: 12.6px/1.6 var(--mono); color: #0e4a42; }
.side-card .sources { margin-top: 10px; }
.board-takeaway { margin-top: 14px; padding: 11px 14px; border-radius: 11px; background: rgba(255,255,255,.1); border: 1px solid rgba(154,234,218,.28); font-size: 13.8px; line-height: 1.68; color: #dff5f1; }
.board-takeaway strong { color: #8cf0dc; }

.filter-bar { display: flex; flex-wrap: wrap; gap: 7px; margin: 12px 0 14px; }
.filter-bar button { border: 1px solid #d5e4e6; background: #f5f9fa; color: #365660; border-radius: 999px; padding: 6px 13px; font-size: 13px; font-weight: 580; transition: all .15s; }
.filter-bar button:hover { background: #e3f4ef; color: #085f53; }
.filter-bar button[aria-pressed="true"] { background: #103f42; color: #fff; border-color: #103f42; }
tr[data-hidden="true"], article.model-card[data-hidden="true"] { display: none; }

.model-cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 15px; margin-top: 14px; }
.model-card { border: 1px solid #dfe9eb; border-radius: 16px; background: #fff; padding: 18px 20px; box-shadow: var(--s-shadow); display: flex; flex-direction: column; scroll-margin-top: 84px; }
.model-card:target { border-color: #2aa897; box-shadow: 0 0 0 3px #20bba724; }
.model-card header { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.model-card h3 { font-size: 16.5px; color: #0f333b; }
.model-card .plugin-id { font: 12px var(--mono); color: #58727b; margin-top: 2px; }
.stage-strip { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; margin: 11px 0 9px; padding: 8px 10px; border-radius: 10px; background: #f4f9f9; border: 1px solid #e1ecee; font-size: 12.5px; color: #19474e; font-weight: 560; }
.stage-strip span.arrow { color: #6c8e94; font-weight: 400; }
.model-meta { display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 12.8px; color: #47626c; margin-bottom: 8px; }
.model-card p.desc { font-size: 13.8px; line-height: 1.72; color: #314d57; }
.model-card .sources { margin-top: auto; padding-top: 11px; }

@media (max-width: 960px) {
  .picker { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .compare-pair, .model-cards { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 520px) {
  .picker { grid-template-columns: minmax(0, 1fr); }
  .board { padding: 14px; }
}
"""


def build_models_html() -> str:
    main_html = f"""    <div class="intro">
      <div>
        <h1>模型架构对照</h1>
        <p class="u-sub">深度对比 <strong>MiniCPM-o 4.5（原生全双工）</strong> 与 <strong>Qwen3-Omni（托管全双工）</strong>，并完整覆盖 vLLM-Omni 上游全部 10 族全双工插件生态。</p>
      </div>
      <p class="baseline">研读快照 <a href="{gh_commit()}" target="_blank" rel="noopener noreferrer"><code>{REV_SHORT}</code></a> · <time datetime="{AUDIT_DATE}">{AUDIT_DATE}</time> · 10 族插件</p>
    </div>

    <nav class="jump-links" aria-label="对照导航">
      <a href="#deep-compare">MiniCPM vs Qwen3 四维深潜</a>
      <a href="#minicpm-delta">MiniCPM 近期 6 项演进</a>
      <a href="#ecosystem">10 族插件全景矩阵</a>
      <a href="#model-cards">10 族模型专题卡片</a>
    </nav>

    <section id="deep-compare" aria-label="MiniCPM-o 4.5 与 Qwen3-Omni 深度对照">
      <div class="picker" role="tablist" aria-label="对比专题切换">
        <button type="button" role="tab" id="topic-input" data-topic="input" aria-selected="true">
          <small>01 · INPUT &amp; CLOCK</small><b>输入时钟与切块</b><i>→</i>
        </button>
        <button type="button" role="tab" id="topic-context" data-topic="context" aria-selected="false">
          <small>02 · KV &amp; HISTORY</small><b>上下文与 KV 管理</b><i>→</i>
        </button>
        <button type="button" role="tab" id="topic-interrupt" data-topic="interrupt" aria-selected="false">
          <small>03 · BARGE-IN &amp; ACK</small><b>打断与回放一致性</b><i>→</i>
        </button>
        <button type="button" role="tab" id="topic-pipeline" data-topic="pipeline" aria-selected="false">
          <small>04 · STAGES &amp; TOOLS</small><b>多阶段合成与并发</b><i>→</i>
        </button>
      </div>

      <div class="board">
        <!-- Topic 1: Input & Clock -->
        <div class="board-panel" data-topic-panel="input">
          <div class="board-head">
            <div>
              <div class="board-kicker">TOPIC 01 · 流式输入与端点触发</div>
              <h2>1 秒原生 Unit 精确占位 vs 持续缓冲 + VAD / SmartTurn 切轮</h2>
            </div>
          </div>
          <div class="compare-pair">
            <div class="side-card">
              <header><h3>MiniCPM-o 4.5（原生单元时钟）</h3><span class="badge badge-teal">1000 ms unit</span></header>
              <ul>
                <li><strong>1 秒音频自动成块：</strong>接收 16 kHz mono <code>pcm_f32le</code>，每凑满 16,000 采样即提交 1 个音频 unit；首窗在 worker 前端补零至 <strong>1035 ms</strong>（即便先发了视觉或文本，首个音频仍走首窗）。</li>
                <li><strong>精确占位防截断：</strong>引擎用 <code>scheduler_token_id</code> 占位，后续纯音频精确占 <strong>13 个位置</strong>；视觉每块 66 位置（HD 基准帧按 <code>max_slice_nums=[2,1]</code> 占 1 或 3 块）。</li>
                <li><strong>音视文交错与 <code>force_listen</code>：</strong>支持音频附带 <code>video_frames</code> 或独立 <code>VISION</code>/<code>TEXT</code> unit；前序片段设 <code>force_listen: true</code> 只入 KV 不开口；支持默认补静音时钟与确定性 <code>clock=&quot;input&quot;</code>。</li>
              </ul>
              <div class="formula">后续 1s 纯音频 = 1(上段末tok) + 1(&lt;/unit&gt;) + 1(&lt;unit&gt;) + 10(音频槽) = 13 位置</div>
              <p class="sources">{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/input.py#L319-L475", "input.py")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/plugin.py#L352-L386", "占位分支")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/stage0.py#L1481-L1501", "首窗补零")}</p>
            </div>
            <div class="side-card">
              <header><h3>Qwen3-Omni（托管轮次提交）</h3><span class="badge badge-blue">VAD / SmartTurn</span></header>
              <ul>
                <li><strong>只缓冲、提交才推理：</strong><code>QwenPcmBuffer.prepare_append</code> 恒返回 <code>None</code>，所有 16 kHz PCM 均事务性暂存至 commit 时刻统一提交（回滚时原字节插回队列头）。</li>
                <li><strong>服务端双模式端点检测：</strong><code>server_vad</code> 使用跨会话微批 Silero VAD 按固定 <code>silence_duration_ms</code> 切轮；<code>semantic_vad</code> 在停顿后调用 <strong>Smart Turn v3.2 ONNX</strong>（Whisper-Tiny 8 秒前补零窗）做语义完整度判断。</li>
                <li><strong>视觉通道严格分离：</strong>拒绝音频 append 附带 <code>video_frames</code>；图像必须经 <code>conversation.item.create</code> 以 <code>input_image</code> base64 传入（缩略至 448×448 RGB），同时原生支持 <code>supports_text_only_turn=True</code>。</li>
              </ul>
              <div class="formula">流式 PCM → Silero VAD 批检测 → [可选 SmartTurn v3.2 8s窗] → 事务性 Commit → 整轮 Prefill</div>
              <p class="sources">{gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/input.py#L65-L98", "qwen3/input.py")} · {gh_blob("vllm_omni/engine/duplex/smart_turn.py#L31-L95", "smart_turn.py")} · {gh_blob("vllm_omni/engine/duplex/turn_detection.py#L360-L495", "turn_detection.py")}</p>
            </div>
          </div>
          <div class="board-takeaway"><strong>选型要点：</strong>需要秒级听/说自主节拍、持续相机帧叠帧或无 VAD 依赖的评测输入时钟（<code>clock=&quot;input&quot;</code>）选 <strong>MiniCPM-o 4.5</strong>；需要自然停顿语义判尾（SmartTurn）或标准 OpenAI <code>conversation.item</code> 图像/纯文本轮次选 <strong>Qwen3-Omni</strong>。</div>
        </div>

        <!-- Topic 2: KV & History -->
        <div class="board-panel" data-topic-panel="context" hidden>
          <div class="board-head">
            <div>
              <div class="board-kicker">TOPIC 02 · 长程上下文与 KV 策略</div>
              <h2>驻留 KV 零拷贝 RoPE 重锚 vs 权威历史 4 策略重渲染</h2>
            </div>
          </div>
          <div class="compare-pair">
            <div class="side-card">
              <header><h3>MiniCPM-o 4.5（驻留 KV + 滑动窗口）</h3><span class="badge badge-teal">RoPE 逆旋转</span></header>
              <ul>
                <li><strong>初始前缀仅算一次：</strong><code>S = system + ref_audio_emb + [initial_user_text]</code>，后续所有 unit 在同一 Stage 0 请求上增量追加；scheduler 每步同步已接受的 <code>completed_token_ids</code> 校正 worker 边界。</li>
                <li><strong><code>basic</code> 零拷贝原地重锚（默认）：</strong>超 8000 位置时向 6000 回落；满足单 KV 管理器、标准 RoPE 与页对齐整 unit 时，释放 <code>[sink_end, moved_from)</code> 整块并对保留 Key 做 <code>-delta</code> RoPE 逆旋转（sink 尾最多残留 <code>block_size - 1</code> 旧 token）。</li>
                <li><strong><code>context</code> 重建回退：</strong>保留最近 24 个 unit，并从淘汰 unit 提取最多 500 token 的<strong>模型自生成文本</strong>作为 <code>previous</code> 全量重建 embedding（原始音画与用户独有数字淘汰后不可恢复）。</li>
              </ul>
              <div class="formula">basic: 释放整页块 + Key(-delta RoPE) 零重算 | context: prefix + previous(≤500tok) + 24 units</div>
              <p class="sources">{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_plan.py#L203-L308", "window_plan.py")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_kv.py#L484-L505", "RoPE 逆旋转")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/stage0.py#L1330-L1357", "context 重建")}</p>
            </div>
            <div class="side-card">
              <header><h3>Qwen3-Omni（4 种 QwenHistoryPolicy）</h3><span class="badge badge-blue">默认 full_history</span></header>
              <ul>
                <li><strong><code>full_history</code>（当前默认）：</strong>完整保留所有有效消息、原始 PCM（含单条删除片段边界）与最多 200 图 / 32 MiB；引擎单次渲染后校验真实展开 token，超限报可恢复 <code>input_capacity_exceeded</code> 而不静默删历史。</li>
                <li><strong><code>recent</code>：</strong>沿用 16 消息、4 音频（8 MiB）、8 图像窗口，支持 L1 <code>context_keep_media_turns</code> 媒体视图淘汰。</li>
                <li><strong><code>bounded_recent</code> 与 <code>incremental</code>：</strong>前者按预算剔除最旧整轮；后者启用后台辅助 Thinker（<code>supports_auxiliary_requests=True</code>）异步折叠旧对话与视觉帧（每 8 帧一摘要、5 中期合 1 长期，上限 15 条），源条目删改时自动撤销派生摘要（禁用工具）。</li>
              </ul>
              <div class="formula">full_history(默认/支持工具) · recent(16msg) · bounded_recent(整轮裁剪) · incremental(后台摘要)</div>
              <p class="sources">{gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/history_policy.py#L647-L784", "history_policy.py")} · {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/history_visual.py#L14-L31", "视觉记忆")} · {gh_blob("docs/design/fullduplex.md#L238-L300", "Qwen 历史设计")}</p>
            </div>
          </div>
          <div class="board-takeaway"><strong>工程权衡：</strong>MiniCPM-o 4.5 用常驻 KV 换取了每轮仅 13 位置的超低 Prefill 延迟，但牺牲了 Prefix Caching 且无法改写历史条目；Qwen3-Omni 以每轮重编码换取了“任意删除/截断/摘要/工具锚点回溯”的完全历史可控性。</div>
        </div>

        <!-- Topic 3: Interruption & Calibration -->
        <div class="board-panel" data-topic-panel="interrupt" hidden>
          <div class="board-head">
            <div>
              <div class="board-kicker">TOPIC 03 · 说话打断、让出与回放校准</div>
              <h2>驻留控制 unit + 语音门控让出 vs 换 Epoch + ASR/语速校准</h2>
            </div>
          </div>
          <div class="compare-pair">
            <div class="side-card">
              <header><h3>MiniCPM-o 4.5（双轨打断 + 语音门控）</h3><span class="badge badge-teal">保留同请求与 KV</span></header>
              <ul>
                <li><strong>驻留打断（默认自动响应）：</strong>取消旧 <code>response_id</code>，在输入队列有序插入不耗 PCM 的 <code>force_listen</code> 控制 unit（补齐 <code>&lt;|turn_eos|&gt;&lt;|listen|&gt;&lt;/unit&gt;</code> 并开空 unit）；经 Stage 0 确认后推进 <code>model_turn_id</code>，下游递增 <code>cache_epoch</code> 丢弃旧 codec 并重置 Talker KV。</li>
                <li><strong>新增语音门控让出（PR #11672）：</strong>开启 <code>allow_speech_interruption=true</code> 后，在 <code>is_speech=True</code> 的 unit 中保留模型采出的 <code>&lt;|listen|&gt;</code>（跳过改写 <code>&lt;|tts_bos|&gt;</code>）并置 <code>end_of_turn=True</code> 自然让出话权。</li>
                <li><strong>换 Epoch 回退与恢复：</strong><code>input.cancel</code> 或控制提交失败回退换 epoch；本地受管副本持久保留上下文快照，远端副本仅留 10 s / 32 窗口交接池；说话中断自动补 <code>&lt;|turn_eos|&gt;</code>。</li>
              </ul>
              <div class="formula">注意：未提交的 250ms 音频在驻留打断后仍保留拼满下一秒；playback.ack 不回滚 Stage 0 KV</div>
              <p class="sources">{gh_blob("vllm_omni/engine/duplex/session/runner.py#L3089-L3126", "驻留打断入口")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni.py#L2189-L2242", "allow_speech_interruption")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_kv.py#L1009-L1078", "跨 Epoch 交接")}</p>
            </div>
            <div class="side-card">
              <header><h3>Qwen3-Omni（中止换 Epoch + 回放校准）</h3><span class="badge badge-blue">160 ms 安全边际</span></header>
              <ul>
                <li><strong>Overlap 触发即刻换 Epoch：</strong>因 <code>supports_core_resumable_request=False</code>，VAD 检测到用户说话重叠时直接中止 Stage 0/1/2 在途请求、递增 <code>session.epoch</code> 并发射 <code>audio.cancelled</code>。</li>
                <li><strong>严格已听历史截断：</strong>配合客户端 <code>playback.ack(played_ms)</code> 与 <code>conversation.item.truncate</code>，按 <code>played_ms - 160 ms</code> 安全边际裁出真正听到的回复前缀。</li>
                <li><strong>双模式异步校准：</strong>服务端可选 <code>history_asr_url</code>（将已播 WAV 调外部 <code>/audio/transcriptions</code> 后对原 Thinker 文本做严格 CJK/词公共前缀匹配，永不用原始 ASR 文本替换原文）或 <code>history_ms_per_token</code>（<code>offset_mapping</code> 按语速截断）。</li>
              </ul>
              <div class="formula">Barge-In → Abort S0/1/2 + epoch++ → HistoryCalibration(≤4条/8MiB, 1000ms预算) → 写回权威历史</div>
              <p class="sources">{gh_blob("vllm_omni/engine/duplex/session/runner.py#L1811-L1887", "overlap barge-in")} · {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/history_asr.py#L22-L92", "ASR 前缀校准")} · {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/history_rate.py#L13-L47", "Token-Rate 校准")}</p>
            </div>
          </div>
          <div class="board-takeaway"><strong>一致性对比：</strong>MiniCPM-o 4.5 在打断响应速度与多轮连贯度上占优（尤其配合 <code>allow_speech_interruption</code> 后可实现自然抢话让出），但 KV 仍残留未播内容；Qwen3-Omni 通过换 Epoch + 回放校准保证了严格的“所听即所记”。</div>
        </div>

        <!-- Topic 4: Pipeline & Concurrency -->
        <div class="board-panel" data-topic-panel="pipeline" hidden>
          <div class="board-head">
            <div>
              <div class="board-kicker">TOPIC 04 · 阶段编排、声码器优化与工具能力</div>
              <h2>单卡 MPS + K25 + Vocoder Graph vs 双卡首包爬坡 + 工具锚点</h2>
            </div>
          </div>
          <div class="compare-pair">
            <div class="side-card">
              <header><h3>MiniCPM-o 4.5（高并发单卡极致榨取）</h3><span class="badge badge-teal">max_sessions: 16</span></header>
              <ul>
                <li><strong>Stage 0 全图与编码加速：</strong>默认单卡 CUDA MPS 共置三阶段；Stage 0 启用 <code>TRITON_ATTN</code> + <code>cudagraph_mode: FULL</code> + <code>ar_default_generation_min_batch_size: 4</code>，H200 配置叠加增量 Fbank、零静音解析捷径与 BF16 LUT 视觉预处理。</li>
                <li><strong>Stage 1 K25 单帧图 + 确认账本：</strong>CUDA MRv2 升级至 <code>num_speculative_tokens: 24</code>（K=25，一步吐满 1 个 Code2Wav 块）+ 单帧/主干 CUDA Graph，并用 <code>_request_codec_history</code> 防止 4096 滚动重算错位。</li>
                <li><strong>Stage 2 多副本与 Thinker-only：</strong>2 副本（H200 4 副本）配 <code>replica_routing_policy: reference</code> + CFM/HiFT CUDA Graph；Thinker-only 跳过未用 <code>llm2tts</code> 隐状态 D2H 拷贝；独享 RFC #10536 ActionCapture 与 <code>/v1/live/sessions</code>。</li>
              </ul>
              <div class="formula">Stage 0 (FULL Graph) → Stage 1 (K25 / NPU K16) → SHM (25+3帧) → Stage 2×2/4 (reference路由)</div>
              <p class="sources">{gh_blob("vllm_omni/deploy/minicpmo_4_5.yaml#L195-L255", "默认 CUDA 配置")} · {gh_blob("vllm_omni/deploy/minicpmo_4_5_duplex_h200.yaml#L1-L42", "H200 配置")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni_tts.py#L1688-L1732", "确认 codec 账本")}</p>
            </div>
            <div class="side-card">
              <header><h3>Qwen3-Omni（双卡首包爬坡 + 原生工具链）</h3><span class="badge badge-blue">tool_mode: declared</span></header>
              <ul>
                <li><strong>双卡分离布局：</strong>GPU 0 独占 Stage 0 Thinker（MoE Triton、<code>0.92</code> 显存、关 prefix caching）；GPU 1 承载 Stage 1 Talker + Stage 2 Code2Wav，<code>cuda_mps: false</code>，默认 <code>max_sessions=1</code>。</li>
                <li><strong>渐进式首包爬坡：</strong>SHM Connector 使用 <code>codec_chunk_ramp: [1, 2, 4, 8, 16, 25]</code> + <code>talker_first_audio: true</code> + 25 帧左上下文，优先压低首音 TTFA，再平滑放大后续块吞吐。</li>
                <li><strong>流式工具调用与锚点拼接：</strong><code>ThinkerToolCursor</code> 在 Stage 0 DELTA 上实时解析 <code>&lt;tool_call&gt;</code> 并抑制同期语音；<code>qwen_call_anchors</code> 在历史准确位置拼接工具轮次，待续答提交后才释放，取消/失败自动退回等待态；支持命名 <code>voice</code> 而拒绝 <code>ref_audio</code>。</li>
              </ul>
              <div class="formula">GPU0 Thinker (ToolCursor) → GPU1 Talker (first_audio) → SHM (ramp 1..25) → Code2Wav 24kHz</div>
              <p class="sources">{gh_blob("vllm_omni/deploy/qwen3_omni_duplex.yaml#L1-L33", "qwen3_omni_duplex.yaml")} · {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/tools_utils.py#L81-L161", "ThinkerToolCursor")} · {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/plugin.py#L629-L860", "工具锚点结算")}</p>
            </div>
          </div>
          <div class="board-takeaway"><strong>能力互补：</strong>MiniCPM-o 4.5 在单卡高并发（16 会话）、参考音频音色克隆、低延迟 K25 合成与 RL ActionCapture 上最成熟；Qwen3-Omni 在声明式函数调用（<code>declared</code> tools）、命名多音色与 <code>/v1/chat/completions</code> 同服复用上最完整。</div>
        </div>
      </div>
    </section>

    <section id="minicpm-delta" class="panel" aria-labelledby="delta-title">
      <h2 id="delta-title">MiniCPM-o 4.5 近期核心演进（<code>68024ea4</code> Dec 8 → <code>{REV_SHORT}</code> Dec 14）</h2>
      <p>相较 12 月 8 日基线文档 <code>vllm_omni_fullduplex_qwen3_minicpm.md</code>，上游已合入 6 项直接影响性能、打断语义与训练闭环的重要提交：</p>
      <div class="table-scroll" tabindex="0" role="region" aria-label="MiniCPM-o 4.5 演进表">
        <table class="wide">
          <thead><tr><th scope="col">PR / 提交</th><th scope="col">演进内容</th><th scope="col">关键机制与影响</th><th scope="col">核验源码</th></tr></thead>
          <tbody>
            <tr>
              <th scope="row"><code>#11850</code> · <code>#11889</code><br/><code>da386ddd</code> / <code>1048a9b6</code></th>
              <td>CUDA MRv2 <strong>K25</strong> Talker 与 Vocoder Graph 复用</td>
              <td><code>num_speculative_tokens: 15 → 24</code>（K=25 对齐整块 25 帧）；新增 <code>NativeTalkerGraphs</code> 主干图、<code>replica_routing_policy: reference</code> 与 <code>flow_encoder_graph</code> / <code>reference_dsp</code></td>
              <td>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/talker_kstep_contract.py#L35-L72", "K25 合同")}<br/>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/talker_backbone.py#L30-L112", "talker_backbone.py")}</td>
            </tr>
            <tr>
              <th scope="row"><code>#12054</code><br/><code>3b60b3ca</code></th>
              <td>K-step 确认 Codec 账本</td>
              <td>K-step 调度器 token 流仅含 <code>0/1</code> 控制符；滚动重置 4096 上下文时改读 <code>_request_codec_history</code> 防止重算错位</td>
              <td>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni_tts.py#L1688-L1732", "minicpmo_4_5_omni_tts.py:1688–1732")}</td>
            </tr>
            <tr>
              <th scope="row"><code>#11672</code><br/><code>4354459f</code></th>
              <td><code>allow_speech_interruption</code> 语音门控让出</td>
              <td>建会话可显式开启：仅在 <code>is_speech=True</code> 时放行模型采出的 <code>&lt;|listen|&gt;</code>（跳过 <code>&lt;|tts_bos|&gt;</code> 改写），并发射 <code>duplex_speech_yield</code> 自然结束本轮</td>
              <td>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni.py#L2189-L2242", "minicpmo_4_5_omni.py:2189–2242")}</td>
            </tr>
            <tr>
              <th scope="row"><code>#11663</code><br/><code>e1d39862</code></th>
              <td>RFC #10536 <strong>DuplexActionCapture</strong></td>
              <td>Stage 0 两阶段采样记录 fp32 截断前联合 logprob + 每作用域确定性 RNG，经独立旁路写入 <code>SessionActionLedger</code> 支撑在策略 RL 训练</td>
              <td>{gh_blob("vllm_omni/model_executor/duplex_action_capture.py#L134-L215", "duplex_action_capture.py")}<br/>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/sampling.py#L134-L154", "sampling.py")}</td>
            </tr>
            <tr>
              <th scope="row"><code>#10814</code><br/><code>e70f3fd6</code></th>
              <td>Thinker-only 跳过未用 <code>llm2tts</code> D2H 拷贝</td>
              <td>检测到无下游阶段（<code>has_downstream_stages=False</code>）时跳过每步 <code>latent</code> 与 <code>duplex_prompt_token_ids</code> 的 GPU→CPU 拷贝</td>
              <td>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni.py#L383-L386", "emit_latent 判定")}<br/>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/minicpmo_4_5_omni.py#L1168-L1195", "make_omni_output_mrv2")}</td>
            </tr>
            <tr>
              <th scope="row"><code>#9220</code><br/><code>1a5d6507</code></th>
              <td>OpenAI Live 会话（<code>/v1/live/sessions</code>）</td>
              <td>新增 <code>minicpmo_4_5/live/</code> 与 <code>minicpmo_4_5_live.yaml</code>（8 会话、20 GiB KV、<code>MiniCPMOLiveLogitsProcessor</code> 语法约束）</td>
              <td>{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/pipeline.py#L53-L60", "pipeline.py:53–60")}<br/>{gh_blob("vllm_omni/deploy/minicpmo_4_5_live.yaml#L1-L60", "minicpmo_4_5_live.yaml")}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="ecosystem" class="panel" aria-labelledby="eco-title">
      <h2 id="eco-title">vLLM-Omni 全部 10 族全双工插件全景矩阵</h2>
      <p>按范式或能力快速筛选，点击模型名跳转到下方专题卡片核对详细机制与源码行号：</p>
      <div class="filter-bar" role="group" aria-label="按范式与能力筛选插件">
        <button type="button" data-filter="all" aria-pressed="true">全部 (10)</button>
        <button type="button" data-filter="native-unit" aria-pressed="false">原生单元时钟 (3)</button>
        <button type="button" data-filter="native-frame" aria-pressed="false">原生帧锁步 (4)</button>
        <button type="button" data-filter="managed" aria-pressed="false">托管 / 主动轮次 (3)</button>
        <button type="button" data-filter="tools" aria-pressed="false">支持工具 / 委派 (6)</button>
        <button type="button" data-filter="video" aria-pressed="false">支持视频 / 相机 (5)</button>
        <button type="button" data-filter="live" aria-pressed="false">支持 /v1/live/sessions (2)</button>
      </div>
      <div class="table-scroll" tabindex="0" role="region" aria-label="10 族全双工插件总表">
        <table class="wide">
          <thead>
            <tr>
              <th scope="col">模型插件</th>
              <th scope="col">范式</th>
              <th scope="col">阶段拓扑</th>
              <th scope="col">默认 YAML (<code>max_sessions</code>)</th>
              <th scope="col">输入 / 周期</th>
              <th scope="col">输出音频</th>
              <th scope="col">关键能力标签</th>
            </tr>
          </thead>
          <tbody>
            <tr data-tags="native-unit video live">
              <th scope="row"><a href="#model-minicpm">MiniCPM-o 4.5</a></th>
              <td><span class="badge badge-teal">原生单元</span></td>
              <td>3 阶段 (Thinker→Talker→Code2Wav) 或 1 阶段纯文本</td>
              <td><code>minicpmo_4_5.yaml</code> (<strong>16</strong>)</td>
              <td>16kHz 单声道 / 1000ms + 视/文</td>
              <td>24kHz 单声道</td>
              <td>驻留打断 · RoPE KV · K25 · ActionCapture · Live</td>
            </tr>
            <tr data-tags="managed tools">
              <th scope="row"><a href="#model-qwen3">Qwen3-Omni</a></th>
              <td><span class="badge badge-blue">托管轮次</span></td>
              <td>3 阶段 (Thinker→Talker→Code2Wav)</td>
              <td><code>qwen3_omni_duplex.yaml</code> (<strong>1</strong>)</td>
              <td>16kHz 单声道 / Commit + 图像/文</td>
              <td>24kHz 单声道</td>
              <td>VAD/SmartTurn · 4 历史策略 · 校准 · Declared 工具</td>
            </tr>
            <tr data-tags="native-frame live">
              <th scope="row"><a href="#model-personaplex">PersonaPlex</a></th>
              <td><span class="badge badge-purple">原生帧锁步</span></td>
              <td>2 阶段 (Helium+Depformer→Mimi Code2Wav)</td>
              <td><code>personaplex.yaml</code> (<strong>2</strong>)</td>
              <td>24kHz 单声道 / <strong>80ms</strong></td>
              <td>24kHz 单声道</td>
              <td>3000 帧滑动 KV · <code>.pt</code> 音色 · 多前端 · Live</td>
            </tr>
            <tr data-tags="native-frame tools">
              <th scope="row"><a href="#model-nemotron">Nemotron VoiceChat</a></th>
              <td><span class="badge badge-purple">原生帧锁步</span></td>
              <td>3 阶段 (FastConformer+NemotronH→EAR-TTS→RVQ-VAE)</td>
              <td><code>nemotron_labs_voicechat_duplex.yaml</code> (<strong>1</strong>)</td>
              <td>16kHz 单声道 / <strong>80ms</strong></td>
              <td>22.05kHz 单声道</td>
              <td>Mamba+KV 混合 · Declared 工具(≤5) + Fast-Path</td>
            </tr>
            <tr data-tags="managed tools video">
              <th scope="row"><a href="#model-aura">Aura Omni / v2</a></th>
              <td><span class="badge badge-amber">主动视觉轮次</span></td>
              <td>4 阶段 (ASR→AURA→Qwen3-TTS→Code2Wav) 或 5 阶段 (+Judge)</td>
              <td><code>aura_omni_v2.yaml</code> (<strong>1</strong>) / 2GPU (<strong>16</strong>)</td>
              <td><strong>视频必选</strong> + 16kHz / 1000ms</td>
              <td>24kHz 单声道</td>
              <td><code>&lt;|silent|&gt;/&lt;|respond|&gt;</code> · Qwen3/LAYA Judge · 并发释放</td>
            </tr>
            <tr data-tags="managed tools video">
              <th scope="row"><a href="#model-joyai">JoyAI-VL Interaction</a></th>
              <td><span class="badge badge-amber">主动视觉轮次</span></td>
              <td>3 阶段 (JoyVL→Qwen3-TTS→Code2Wav) 或 4 阶段 (+ASR)</td>
              <td><code>joyai_vl_interaction_duplex.yaml</code> (<strong>1</strong>)</td>
              <td>视频/图/文 + 可选 16kHz ASR</td>
              <td>24kHz 单声道</td>
              <td>动作标签解析 · 句级流式 TTS · Delegate 工具</td>
            </tr>
            <tr data-tags="native-frame">
              <th scope="row"><a href="#model-haru">Haru</a></th>
              <td><span class="badge badge-purple">单阶段锁步</span></td>
              <td><strong>1 阶段</strong> (Haru AR + MeanFlow + VibeVoice)</td>
              <td><code>haru.yaml</code> (<strong>2</strong>) / 122B (<strong>128</strong>)</td>
              <td>24kHz 单声道 / <strong>134ms</strong> (7.5Hz)</td>
              <td>24kHz 单声道</td>
              <td>零 SHM 跳转 · 180s 克隆 · DRY/CFG · 多前端</td>
            </tr>
            <tr data-tags="native-frame">
              <th scope="row"><a href="#model-magenta">Magenta RealTime 3</a></th>
              <td><span class="badge badge-purple">单阶段音乐锁步</span></td>
              <td><strong>1 阶段</strong> (MRT3 + Depthformer + SpectroStream)</td>
              <td><code>magenta_realtime_3.yaml</code> (<strong>4</strong>)</td>
              <td><strong>48kHz 立体声 2ch</strong> / <strong>40ms</strong></td>
              <td>48kHz 立体声</td>
              <td>首个多声道 &amp; 纯音频输出 · MusicCoCa · 多前端</td>
            </tr>
            <tr data-tags="native-unit tools video">
              <th scope="row"><a href="#model-venus">Realtime-Venus</a></th>
              <td><span class="badge badge-teal">原生单元 + 委派</span></td>
              <td>3 阶段（复用 <code>MINICPMO_4_5_PIPELINE</code>）</td>
              <td><code>realtime_venus_omni.yaml</code> (<strong>16</strong>)</td>
              <td>16kHz 单声道 / 1000ms + 视/文</td>
              <td>24kHz 单声道</td>
              <td>继承 MiniCPM · <code>&lt;delegate&gt;/&lt;backend&gt;</code> · 关驻留打断</td>
            </tr>
            <tr data-tags="native-unit tools video">
              <th scope="row"><a href="#model-sage">Sage-Interaction</a></th>
              <td><span class="badge badge-teal">原生三态 + 委派</span></td>
              <td>3 阶段（复用 <code>MINICPMO_4_5_PIPELINE</code>）</td>
              <td><code>sage_interaction.yaml</code> (<strong>16</strong>)</td>
              <td>16kHz 单声道 / 1000ms + 视/文</td>
              <td>24kHz 单声道</td>
              <td><code>&lt;|listen|&gt;/&lt;|speak|&gt;/&lt;|delegate|&gt;</code> 三态 · K16 · 关驻留打断</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section id="model-cards" aria-labelledby="cards-title">
      <h2 id="cards-title" class="section-title">10 族模型插件专题卡片</h2>
      <div class="model-cards">
        <article class="model-card" id="model-minicpm" data-tags="native-unit video live">
          <header>
            <div><h3>1. MiniCPM-o 4.5</h3><div class="plugin-id">MiniCPMO45DuplexPlugin · plugin_id=&quot;minicpmo_4_5&quot;</div></div>
            <span class="badge badge-teal">原生单元全双工标杆</span>
          </header>
          <div class="stage-strip"><span>S0 Thinker (MRv2 + WindowKV)</span><span class="arrow">→</span><span>S1 Talker (K25/K16)</span><span class="arrow">→</span><span>S2 Code2Wav ×2/4</span></div>
          <div class="model-meta"><span>输入：16kHz/1s + 视/文</span><span>输出：24kHz + 转写 / 纯文本</span><span>并发：16 会话</span></div>
          <p class="desc">唯一完整实现<strong>驻留打断</strong>、<strong>Paged KV 零拷贝 RoPE 逆旋转</strong>、<strong>两阶段策略采样</strong>、<strong>语音门控让出（<code>allow_speech_interruption</code>）</strong>、<strong>RFC #10536 ActionCapture</strong> 与 <strong>Thinker-only 零 D2H</strong> 的全双工标杆实现。另有 12 份部署 YAML 覆盖单卡 MPS、单 H200 4 副本、2/3/4/8 卡与 <code>/v1/live/sessions</code>。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/plugin.py#L755-L1050", "plugin.py")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/capabilities.py#L14-L60", "capabilities.py")} · {gh_blob("vllm_omni/deploy/minicpmo_4_5.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-qwen3" data-tags="managed tools">
          <header>
            <div><h3>2. Qwen3-Omni</h3><div class="plugin-id">Qwen3OmniDuplexPlugin · plugin_id=&quot;qwen3-omni&quot;</div></div>
            <span class="badge badge-blue">托管轮次全双工标杆</span>
          </header>
          <div class="stage-strip"><span>VAD / SmartTurn v3.2</span><span class="arrow">→</span><span>S0 Thinker (MoE)</span><span class="arrow">→</span><span>S1 Talker</span><span class="arrow">→</span><span>S2 Code2Wav</span></div>
          <div class="model-meta"><span>输入：16kHz Commit + 图像/文</span><span>输出：24kHz + 转写/工具</span><span>默认并发：1 会话</span></div>
          <p class="desc">面向非原生全双工多模态大模型的标准托管范式：以 Silero VAD 与 SmartTurn v3.2 8s 窗切轮，通过 4 种 <code>QwenHistoryPolicy</code>（默认 <code>full_history</code>，支持后台 <code>incremental</code> 视文摘要）重渲染上下文，配合 <code>ThinkerToolCursor</code> 流式工具锚点拼接与 160ms 安全边际 ASR/Token-Rate 回放校准，兼顾 <code>/v1/chat/completions</code> 同服。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/plugin.py#L383-L545", "plugin.py")} · {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/history_policy.py#L647-L784", "history_policy.py")} · {gh_blob("vllm_omni/deploy/qwen3_omni_duplex.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-personaplex" data-tags="native-frame live">
          <header>
            <div><h3>3. PersonaPlex</h3><div class="plugin-id">PersonaPlexDuplexPlugin · plugin_id=&quot;personaplex&quot;</div></div>
            <span class="badge badge-purple">Moshi 80ms 帧锁步</span>
          </header>
          <div class="stage-strip"><span>S0 Helium + Depformer (17-row Mimi)</span><span class="arrow">→</span><span>S1 Mimi Code2Wav</span></div>
          <div class="model-meta"><span>输入：24kHz / 80ms (1920 smp)</span><span>输出：24kHz 帧流</span><span>并发：2 会话 · 支持多前端</span></div>
          <p class="desc">纯锁步原生全双工（Moshi 微调）：每 80ms 帧执行 1 token 时间步解码与 Depformer，3000 帧滑动 KV 释放旧页，内建 <code>.pt</code> 音色与人设首帧预填，Stage 1 强制 <code>RequestOutputKind.DELTA</code> 避免 <code>O(n²)</code> 波形拼接；显式关闭 Barge-In、Commit 与 Resume，支持多前端与 <code>/v1/live/sessions</code>，并提供 RTX 5080 16GB 在线 FP8 配置。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/personaplex/duplex/plugin.py#L89-L200", "plugin.py")} · {gh_blob("docs/design/fullduplex-personaplex.md#L1-L100", "设计文档")} · {gh_blob("vllm_omni/deploy/personaplex.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-nemotron" data-tags="native-frame tools">
          <header>
            <div><h3>4. Nemotron VoiceChat</h3><div class="plugin-id">NemotronVoiceChatDuplexPlugin · plugin_id=&quot;nemotron_voicechat&quot;</div></div>
            <span class="badge badge-purple">混合 Mamba + EAR-TTS</span>
          </header>
          <div class="stage-strip"><span>S0 FastConformer + NemotronH</span><span class="arrow">→</span><span>S1 EAR-TTS (Gemma3)</span><span class="arrow">→</span><span>S2 RVQ-VAE</span></div>
          <div class="model-meta"><span>输入：16kHz / 80ms (1280 smp)</span><span>输出：22.05kHz</span><span>工具：Declared ≤5 + Fast-Path</span></div>
          <p class="desc">每 80ms 帧保持 NemotronH 混合 Mamba-SSM（fp32 cache）与 KV 驻留态；Stage 1 使用基于 Gemma3 的原生 <strong>EAR-TTS</strong>（PagedAttention + CUDA Graph + MoG 采样）输出 31 量化器 RVQ 码栈；支持声明式工具调用（最多 5 个）并在函数调用期间开启 <strong>Fast-Path 背靠背解码</strong>与自动结果续答。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/nemotron_voicechat/duplex/plugin.py#L243-L420", "plugin.py")} · {gh_blob("vllm_omni/model_executor/models/nemotron_voicechat/duplex/capabilities.py#L12-L58", "capabilities.py")} · {gh_blob("vllm_omni/deploy/nemotron_labs_voicechat_duplex.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-aura" data-tags="managed tools video">
          <header>
            <div><h3>5. Aura Omni / AURA v2 (+ResponseJudge)</h3><div class="plugin-id">AuraDuplexPlugin · plugin_id=&quot;aura_omni&quot;</div></div>
            <span class="badge badge-amber">主动视觉 + 前置判别</span>
          </header>
          <div class="stage-strip"><span>S0 ASR</span><span class="arrow">→</span><span>[S1 Judge]</span><span class="arrow">→</span><span>AURA VL</span><span class="arrow">→</span><span>Qwen3-TTS</span><span class="arrow">→</span><span>Code2Wav</span></div>
          <div class="model-meta"><span>输入：视频必选 + 16kHz 音频</span><span>输出：24kHz</span><span>并发：1 (2GPU 达 16)</span></div>
          <p class="desc">面向主动视觉对话的 4/5 阶段管线：AURA v2 通过 <code>two_token_logits</code> 在步 0 强制门控 <code>&lt;|silent|&gt;</code> / <code>&lt;|respond|&gt;</code>；可选前置 <code>ResponseJudge</code>（Qwen3 1-token YES/NO 或 LAYA 分类器）提前滤除噪声与旁白；支持 <code>supports_concurrent_turn_requests=True</code>，AURA 结束即释放下一轮提交，无需等 TTS 排空。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/aura_omni/duplex/plugin.py#L167-L300", "plugin.py")} · {gh_blob("docs/design/aura_v2_duplex.md#L1-L110", "AURA v2 设计")} · {gh_blob("vllm_omni/deploy/aura_omni_v2_2gpu.yaml", "2GPU YAML")}</p>
        </article>

        <article class="model-card" id="model-joyai" data-tags="managed tools video">
          <header>
            <div><h3>6. JoyAI-VL Interaction</h3><div class="plugin-id">JoyAIDuplexPlugin · plugin_id=&quot;joyai_vl_interaction&quot;</div></div>
            <span class="badge badge-amber">视觉动作 + 句级 TTS</span>
          </header>
          <div class="stage-strip"><span>[S0 ASR 旁路]</span><span class="arrow">→</span><span>JoyVL (Qwen3VL)</span><span class="arrow">→</span><span>Qwen3-TTS 句级流</span><span class="arrow">→</span><span>Code2Wav</span></div>
          <div class="model-meta"><span>输入：视频/图/文 + 可选 ASR</span><span>输出：24kHz</span><span>工具：delegate_only ≤1</span></div>
          <p class="desc">基于 <code>output_parser.py</code> 实时解析 <code>&lt;/silence&gt;</code>、<code>&lt;/response&gt;</code> 与 <code>&lt;/delegation&gt;</code> 动作标记，通过 <code>plan_partial_stage_output</code> 按句子切分并增量送往 Qwen3-TTS 压低首句延迟；支持 4 阶段 ASR 变体（无音频请求直接旁路 Stage 0 进入 JoyVL），并具备分层视觉/文本记忆。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/joyai_vl_interaction/duplex/plugin.py#L105-L240", "plugin.py")} · {gh_blob("vllm_omni/model_executor/models/joyai_vl_interaction/duplex/output_parser.py#L9-L75", "output_parser.py")} · {gh_blob("vllm_omni/deploy/joyai_vl_interaction_duplex.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-haru" data-tags="native-frame">
          <header>
            <div><h3>7. Haru (4B / 122B-A10B MoE)</h3><div class="plugin-id">HaruDuplexPlugin · plugin_id=&quot;haru&quot;</div></div>
            <span class="badge badge-purple">单阶段 MeanFlow 高并发</span>
          </header>
          <div class="stage-strip"><span>S0 Haru AR + MeanFlow Head + VibeVoice Codec (零 SHM 跳转)</span></div>
          <div class="model-meta"><span>输入：24kHz / 134ms (7.5Hz)</span><span>输出：24kHz</span><span>并发：2 / 96 (NVFP4) / 128 (TP4)</span></div>
          <p class="desc">将 AR 主干、MeanFlow 声学头与 VibeVoice 编解码融合在单一 Stage 0 内，每 133.3ms 追加 1 位置同步融合用户音频隐状态与上步输出；支持最长 180s <code>ref_audio</code> 克隆与 DRY 重复惩罚 / CFG / <code>eop_bias</code> 不可变会话旋钮；122B MoE 在 4 卡 TP4 下支持高达 <strong>128 并发会话</strong>，单卡 Blackwell NVFP4 支持 96 会话。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/haru/duplex/plugin.py#L51-L225", "plugin.py")} · {gh_blob("vllm_omni/model_executor/models/haru/pipeline.py#L18-L38", "pipeline.py")} · {gh_blob("vllm_omni/deploy/haru_122b.yaml", "122B YAML")}</p>
        </article>

        <article class="model-card" id="model-magenta" data-tags="native-frame">
          <header>
            <div><h3>8. Magenta RealTime 3 (PR #12178)</h3><div class="plugin-id">MagentaRealtime3DuplexPlugin · plugin_id=&quot;magenta_realtime_3&quot;</div></div>
            <span class="badge badge-purple">48kHz 立体声实时音乐</span>
          </header>
          <div class="stage-strip"><span>S0 MRT3 + 12-CB Depthformer + SpectroStream (模型内 CUDA Graph)</span></div>
          <div class="model-meta"><span>输入：48kHz 立体声 2ch / 40ms (25Hz)</span><span>输出：48kHz 立体声纯音频</span><span>并发：4 会话</span></div>
          <p class="desc">全仓首个<strong>多声道交错 PCM（<code>input_audio_channels=2</code>）</strong>与<strong>纯音频输出</strong>插件：以 50 帧内部注意力窗（<code>requires_model_runner_kv=False</code>）与 <code>mrt3_graph_sizes: [1..4]</code> 在单阶段 40ms 周期内完成伴奏生成，经 MusicCoCa TFLite 模型将文本或 0–30s 参考音频编码为 12 路风格控制 token，支持 <code>clock=&quot;input&quot;</code> 与多前端扩展。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/magenta_realtime_3/duplex/plugin.py#L93-L200", "plugin.py")} · {gh_blob("vllm_omni/model_executor/models/magenta_realtime_3/duplex/capabilities.py#L9-L46", "capabilities.py")} · {gh_blob("vllm_omni/deploy/magenta_realtime_3.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-venus" data-tags="native-unit tools video">
          <header>
            <div><h3>9. Realtime-Venus</h3><div class="plugin-id">RealtimeVenusDuplexPlugin · plugin_id=&quot;realtime_venus_omni&quot;</div></div>
            <span class="badge badge-teal">MiniCPM 子类 + 委派</span>
          </header>
          <div class="stage-strip"><span>复用 MINICPMO_4_5_PIPELINE + VenusDataPlane (DelegateParser)</span></div>
          <div class="model-meta"><span>输入：16kHz / 1s + 视/文</span><span>工具：delegate_only ≤1 (自动续答)</span><span>并发：16 会话</span></div>
          <p class="desc">继承 <code>MiniCPMO45DuplexPlugin</code>，以共享 <code>delegation.py</code> 从 Talker 语音条件中屏蔽 <code>&lt;delegate&gt;</code> 标签，并通过 <code>DelegateParser</code> 约束每轮最多 1 个不嵌套委派查询（≤4000 字符）；外部结果经 <code>split_special_tokens=True</code> 防注入后包入 <code>&lt;backend&gt;</code> 自动续答；主动关闭驻留打断（<code>interruption_payload() -&gt; None</code>）确保工具取消边界清晰。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/realtime_venus/duplex.py#L41-L195", "realtime_venus/duplex.py")} · {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/delegation.py#L36-L115", "shared delegation.py")} · {gh_blob("vllm_omni/deploy/realtime_venus_omni.yaml", "deploy YAML")}</p>
        </article>

        <article class="model-card" id="model-sage" data-tags="native-unit tools video">
          <header>
            <div><h3>10. Sage-Interaction (InternLM)</h3><div class="plugin-id">SageInteractionDuplexPlugin · plugin_id=&quot;sage_interaction&quot;</div></div>
            <span class="badge badge-teal">原生三态决策 + 委派</span>
          </header>
          <div class="stage-strip"><span>复用 MINICPMO_4_5_PIPELINE (vocab=151749 · Stage 1 回退 K16)</span></div>
          <div class="model-meta"><span>决策：‹|listen|› / ‹|speak|› / ‹|delegate|›</span><span>默认开启语音让出</span><span>并发：16 会话</span></div>
          <p class="desc">继承 <code>MiniCPMO45DuplexPlugin</code>，通过 <code>vocab_size == 151749</code>（token <code>151748 = &lt;|delegate|&gt;</code>）将二元听说扩展为<strong>三态原生决策</strong>；默认开启 <code>allow_speech_interruption=True</code>，动态放宽 <code>max_tokens</code> 容纳完整 JSON 委派查询，并以结构化 <code>delegate_result</code> 信封回注 Thinker；显式关闭驻留打断与窗口回放（<code>session_window_replay: False</code>）。</p>
          <p class="sources">{gh_blob("vllm_omni/model_executor/models/sage_interaction/duplex/plugin.py#L228-L340", "sage/plugin.py")} · {gh_blob("vllm_omni/model_executor/models/sage_interaction/pipeline.py#L15-L43", "sage/pipeline.py")} · {gh_blob("vllm_omni/deploy/sage_interaction.yaml", "deploy YAML")}</p>
        </article>
      </div>
    </section>"""

    extra_body = """<script>(() => {
  'use strict';
  const tabs = [...document.querySelectorAll('[data-topic]')];
  const panels = [...document.querySelectorAll('[data-topic-panel]')];
  function selectTopic(id, pushHash = false) {
    tabs.forEach(t => t.setAttribute('aria-selected', String(t.dataset.topic === id)));
    panels.forEach(p => { p.hidden = p.dataset.topicPanel !== id; });
    if (pushHash) history.replaceState(null, '', '#topic-' + id);
  }
  tabs.forEach(t => t.addEventListener('click', () => selectTopic(t.dataset.topic, true)));
  function syncFromHash() {
    const m = /^#topic-(input|context|interrupt|pipeline)$/.exec(location.hash);
    if (m) selectTopic(m[1], false);
  }
  window.addEventListener('hashchange', syncFromHash);
  syncFromHash();

  const filterBtns = [...document.querySelectorAll('[data-filter]')];
  const filterItems = [...document.querySelectorAll('[data-tags]')];
  function applyFilter(key) {
    filterBtns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === key)));
    filterItems.forEach(el => {
      const tags = (el.dataset.tags || '').split(/\s+/);
      const show = key === 'all' || tags.includes(key);
      el.dataset.hidden = show ? 'false' : 'true';
    });
  }
  filterBtns.forEach(b => b.addEventListener('click', () => applyFilter(b.dataset.filter)));
})();</script>"""

    return wrap_page(
        title="vLLM-Omni 全双工 · 模型架构对照",
        screen="models",
        extra_css=MODELS_CSS,
        main_html=main_html,
        extra_body_html=extra_body,
    )
