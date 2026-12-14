"""Generator for decision.html (架构决策)."""

from __future__ import annotations

from .chrome import AUDIT_DATE, REV_SHORT, gh_blob, gh_commit, wrap_page

DECISION_CSS = """
.verdict-strip { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-bottom: 22px; }
.verdict-card { background: #fff; border: 1px solid #dfe9eb; border-radius: 16px; padding: 16px 18px; box-shadow: var(--s-shadow); }
.verdict-card b { display: block; font-size: 14.5px; color: #095b50; margin-bottom: 5px; }
.verdict-card.warn b { color: #8c4b12; }
.verdict-card.plan b { color: #4d3584; }
.verdict-card p { font-size: 13.6px; line-height: 1.68; color: #36525c; }

.bp-panel { background: #fff; border: 1px solid #dfe9eb; border-radius: 20px; box-shadow: var(--s-shadow); overflow: hidden; margin-bottom: 24px; }
.bp-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; padding: 16px 22px 12px; border-bottom: 1px solid #e7eff0; }
.bp-head h2 { font-size: 18px; color: #102f37; }
.chipset { display: inline-flex; gap: 4px; border: 1px solid #dde8ea; border-radius: 12px; background: #f3f7f8; padding: 4px; flex-wrap: wrap; }
.chipset button { border: 0; background: none; font-size: 13.5px; font-weight: 580; color: #4e6670; padding: 7px 14px; border-radius: 8px; transition: background .15s, color .15s; }
.chipset button[aria-pressed="true"] { background: #0d6a5f; color: #fff; }
.chipset button:not([aria-pressed="true"]):hover { background: #e5f1ef; color: #0d5d54; }
.bp-body { padding: 18px 22px 20px; }
.bp-view[hidden] { display: none; }
.bp-svg-wrap { overflow-x: auto; background: #f8fbfb; border: 1px solid #e2ecee; border-radius: 14px; padding: 14px; }
.bp-svg-wrap svg { display: block; width: 100%; min-width: 720px; height: auto; }
.bp-caption { margin-top: 11px; font-size: 13.8px; color: #36525b; line-height: 1.7; }

.adr-sec { padding: 24px 26px; }
.adr-kicker { font: 700 12px/1.4 var(--mono); letter-spacing: .06em; color: #0b7265; text-transform: uppercase; margin-bottom: 6px; }
.adr-sec h2 { font-size: 21px; line-height: 1.35; margin-bottom: 8px; }
.adr-lead { font-size: 15px; line-height: 1.75; color: #2d4a54; }
.twocol { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin-top: 14px; }
.twocol article { border: 1px solid #e1ebed; border-radius: 14px; padding: 15px 17px; background: #fafdfd; }
.twocol article.highlight { background: linear-gradient(125deg, #eefaf6, #fafefd 75%); border-color: #c5e6dc; }
.twocol article.caution { background: linear-gradient(125deg, #fff8ef, #fffdfa 75%); border-color: #f0d7b8; }
.twocol h3 { margin: 0 0 6px; font-size: 15px; color: #10353d; }
.twocol p, .twocol li { font-size: 13.8px; line-height: 1.72; color: #355059; }
.twocol ul { margin: 6px 0 0; padding-left: 18px; }

details.repro { margin-top: 14px; border: 1px solid #dfe9eb; border-radius: 12px; background: #f7fafb; overflow: hidden; }
details.repro summary { cursor: pointer; padding: 10px 14px; font-size: 13.8px; font-weight: 620; color: #0b655a; }
details.repro summary:hover { background: #edf6f3; }
details.repro .repro-body { padding: 4px 15px 14px; font-size: 13.6px; color: #334e57; line-height: 1.72; }

.roadmap-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-top: 14px; }
.phase-card { border: 1px solid #dce8ea; border-radius: 14px; padding: 16px; background: #fbfdfd; }
.phase-card h3 { margin: 0 0 8px; font-size: 15px; color: #0e3f45; display: flex; align-items: center; gap: 8px; }
.phase-card ul { margin: 0; padding-left: 18px; font-size: 13.6px; line-height: 1.7; color: #355059; }
.phase-card li + li { margin-top: 5px; }

@media (max-width: 900px) {
  .verdict-strip, .twocol, .roadmap-grid { grid-template-columns: minmax(0, 1fr); }
  .adr-sec { padding: 18px; }
}
"""


BLUEPRINT_NOW_SVG = """<svg viewBox="0 0 960 330" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Segoe UI,PingFang SC,sans-serif">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" markerWidth="7" markerHeight="7" refX="9" refY="5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#527574"/>
    </marker>
    <marker id="arr-warn" viewBox="0 0 10 10" markerWidth="7" markerHeight="7" refX="9" refY="5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#b85a26"/>
    </marker>
  </defs>
  <rect x="12" y="14" width="936" height="302" rx="14" fill="#ffffff" stroke="#d8e5e7"/>
  <text x="28" y="39" font-size="13" font-weight="700" fill="#506b74">现状拓扑（7b750f2e）：统一 DuplexOmni 承载 10 族插件，但与 Live 双栈并行且多前端受限</text>

  <!-- Left Entrypoints -->
  <rect x="28" y="60" width="188" height="94" rx="11" fill="#134746"/>
  <text x="44" y="88" font-size="14" font-weight="700" fill="#ffffff">/v1/realtime · /v1/duplex</text>
  <text x="44" y="109" font-size="12" fill="#cdece4">DuplexOmni + EventJournal</text>
  <text x="44" y="128" font-size="11.5" fill="#ffd9b3">7/10 模型禁 multi-worker (P1)</text>

  <rect x="28" y="182" width="188" height="94" rx="11" fill="#fff2e4" stroke="#d89d6c" stroke-width="1.4"/>
  <text x="44" y="208" font-size="14" font-weight="700" fill="#823f1d">/v1/live/sessions</text>
  <text x="44" y="228" font-size="12" fill="#6f4c35">AsyncOmni 独立分支 (P2)</text>
  <text x="44" y="248" font-size="11.5" fill="#823f1d">重复 live/ 处理器 · 单前端</text>

  <!-- Center Session Monolith -->
  <rect x="262" y="54" width="272" height="148" rx="12" fill="#edf6f4" stroke="#85bca9" stroke-width="1.3"/>
  <text x="278" y="79" font-size="14" font-weight="700" fill="#0d5448">Session Core (12,292 LOC · P8)</text>
  <rect x="276" y="92" width="116" height="44" rx="8" fill="#ffffff" stroke="#b9d6cf"/>
  <text x="286" y="112" font-size="12.5" font-weight="650" fill="#112d35">Runner (4,028L)</text>
  <text x="286" y="128" font-size="11" fill="#9c2f1f">无界 Mailbox (P5)</text>
  <rect x="404" y="92" width="116" height="44" rx="8" fill="#ffffff" stroke="#b9d6cf"/>
  <text x="414" y="112" font-size="12.5" font-weight="650" fill="#112d35">ModelChannel</text>
  <text x="414" y="128" font-size="11" fill="#4f6c75">2,625L · 静音续推</text>
  <rect x="276" y="146" width="244" height="42" rx="8" fill="#ffffff" stroke="#b9d6cf"/>
  <text x="286" y="165" font-size="12" font-weight="650" fill="#112d35">Ledgers: History · Playback · Calibration · Tools · RL</text>
  <text x="286" y="180" font-size="11" fill="#506b74">OutputBuffer 2 MiB 溢出直接杀会话 (P5)</text>

  <!-- SPI Bar -->
  <rect x="262" y="218" width="272" height="62" rx="10" fill="#f3effc" stroke="#b29fd6" stroke-width="1.3"/>
  <text x="278" y="242" font-size="13.5" font-weight="700" fill="#523783">DuplexModelPlugin (55+ Hooks)</text>
  <text x="278" y="262" font-size="11.5" fill="#5f4a86">47 Capabilities · Venus/Sage 误继承 ActionCapture (P7)</text>

  <!-- Right Execution -->
  <rect x="588" y="54" width="340" height="226" rx="12" fill="#f2f7fc" stroke="#8eb4d6" stroke-width="1.3"/>
  <text x="604" y="79" font-size="14" font-weight="700" fill="#1d4a6e">MRv2 Multi-Stage &amp; 10 插件执行面</text>
  <rect x="604" y="94" width="148" height="72" rx="9" fill="#ffffff" stroke="#b5cfe6"/>
  <text x="614" y="115" font-size="12.5" font-weight="700" fill="#134746">原生驻留族 (7 模型)</text>
  <text x="614" y="133" font-size="11" fill="#3a5964">MiniCPM · PersonaPlex · Haru</text>
  <text x="614" y="149" font-size="11" fill="#9c2f1f">无 KV 回滚 (P3) · 远端10s窗(P4)</text>

  <rect x="764" y="94" width="148" height="72" rx="9" fill="#ffffff" stroke="#b5cfe6"/>
  <text x="774" y="115" font-size="12.5" font-weight="700" fill="#235480">托管/主动轮次 (3 模型)</text>
  <text x="774" y="133" font-size="11" fill="#3a5964">Qwen3 · Aura(+Judge) · JoyAI</text>
  <text x="774" y="149" font-size="11" fill="#506b74">每轮重编码 + 校准 + 工具拼接</text>

  <rect x="604" y="180" width="308" height="84" rx="9" fill="#ffffff" stroke="#b5cfe6"/>
  <text x="616" y="201" font-size="12.5" font-weight="700" fill="#1d4a6e">Stage 1 Talker (K25/K16) → SHM → Stage 2 Code2Wav</text>
  <text x="616" y="220" font-size="11.5" fill="#3b5a65">• CUDA MPS 单卡共置 · S2 reference 路由 + CFM/HiFT Graph</text>
  <text x="616" y="238" font-size="11.5" fill="#9c2f1f">• SHM FIFO 广播唤醒全副本 (P6) · 副本宕机连坐空闲会话</text>
  <text x="616" y="255" font-size="11.5" fill="#506b74">• Haru / Magenta 走单阶段零 SHM 融合架构</text>

  <!-- Arrows -->
  <line x1="216" y1="107" x2="258" y2="107" stroke="#527574" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="216" y1="229" x2="584" y2="132" stroke="#b85a26" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arr-warn)"/>
  <line x1="534" y1="126" x2="584" y2="126" stroke="#527574" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="398" y1="202" x2="398" y2="216" stroke="#527574" stroke-width="1.8" marker-end="url(#arr)"/>
  <line x1="534" y1="248" x2="584" y2="220" stroke="#527574" stroke-width="2" marker-end="url(#arr)"/>
</svg>"""


BLUEPRINT_TARGET_SVG = """<svg viewBox="0 0 960 330" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Segoe UI,PingFang SC,sans-serif">
  <defs>
    <marker id="arr-t" viewBox="0 0 10 10" markerWidth="7" markerHeight="7" refX="9" refY="5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#0a7567"/>
    </marker>
  </defs>
  <rect x="12" y="14" width="936" height="302" rx="14" fill="#ffffff" stroke="#c7e4dc"/>
  <text x="28" y="39" font-size="13" font-weight="700" fill="#095f53">目标收敛架构：统一传输适配 + 4 正交插件 Trait + 有界背压 + KV 单元检查点回滚</text>

  <!-- Unified Entry -->
  <rect x="28" y="62" width="184" height="214" rx="12" fill="#134746"/>
  <text x="44" y="90" font-size="14" font-weight="700" fill="#ffffff">统一传输适配层</text>
  <rect x="42" y="106" width="156" height="44" rx="8" fill="#1c5f5d"/>
  <text x="52" y="125" font-size="12.5" font-weight="650" fill="#ffffff">/v1/realtime · /v1/duplex</text>
  <text x="52" y="141" font-size="11" fill="#bfeae1">三层协议 + 粘性 Resume 路由</text>
  <rect x="42" y="160" width="156" height="44" rx="8" fill="#1c5f5d"/>
  <text x="52" y="179" font-size="12.5" font-weight="650" fill="#ffffff">/v1/live/sessions 适配</text>
  <text x="52" y="195" font-size="11" fill="#bfeae1">收归 DuplexOmni 复用插件</text>
  <rect x="42" y="214" width="156" height="46" rx="8" fill="#1c5f5d"/>
  <text x="52" y="233" font-size="12.5" font-weight="650" fill="#ffffff">容量感知健康探针</text>
  <text x="52" y="249" font-size="11" fill="#bfeae1">/health 暴露剩余可用副本组</text>

  <!-- Slim Session Core -->
  <rect x="254" y="62" width="290" height="214" rx="12" fill="#ebfaf5" stroke="#72b9a5" stroke-width="1.4"/>
  <text x="270" y="88" font-size="14" font-weight="700" fill="#09594d">精简会话内核 + 4 正交 Trait</text>
  <rect x="270" y="102" width="258" height="46" rx="8" fill="#ffffff" stroke="#a6d7c8"/>
  <text x="282" y="121" font-size="12.5" font-weight="650" fill="#112d35">有界多优先级 Mailbox + 响应级降级背压</text>
  <text x="282" y="138" font-size="11" fill="#0a6457">取消控制优先 · 慢消费先弃旧轮不杀会话</text>

  <rect x="270" y="158" width="124" height="48" rx="8" fill="#ffffff" stroke="#a6d7c8"/>
  <text x="280" y="177" font-size="12" font-weight="700" fill="#0e5449">ResumableUnit</text>
  <text x="280" y="194" font-size="10.8" fill="#4f6c75">驻留/滑窗/KV检查点</text>
  <rect x="404" y="158" width="124" height="48" rx="8" fill="#ffffff" stroke="#a6d7c8"/>
  <text x="414" y="177" font-size="12" font-weight="700" fill="#21537f">HistoryPolicy</text>
  <text x="414" y="194" font-size="10.8" fill="#4f6c75">历史视图/校准/摘要</text>
  <rect x="270" y="214" width="124" height="48" rx="8" fill="#ffffff" stroke="#a6d7c8"/>
  <text x="280" y="233" font-size="12" font-weight="700" fill="#6d4319">ToolLifecycle</text>
  <text x="280" y="250" font-size="10.8" fill="#4f6c75">Declared / Delegate</text>
  <rect x="404" y="214" width="124" height="48" rx="8" fill="#ffffff" stroke="#a6d7c8"/>
  <text x="414" y="233" font-size="12" font-weight="700" fill="#523783">ActionCapture</text>
  <text x="414" y="250" font-size="10.8" fill="#4f6c75">显式 Opt-In · 禁误继承</text>

  <!-- Execution Target -->
  <rect x="586" y="62" width="346" height="214" rx="12" fill="#f1f7fd" stroke="#80acd4" stroke-width="1.4"/>
  <text x="602" y="88" font-size="14" font-weight="700" fill="#1a4970">高确定性执行面与定向 IPC</text>
  <rect x="602" y="102" width="314" height="50" rx="8" fill="#ffffff" stroke="#b3d0e8"/>
  <text x="614" y="122" font-size="12.5" font-weight="650" fill="#134746">Unit 边界 KV 检查点回滚（接通 playback.ack）</text>
  <text x="614" y="139" font-size="11" fill="#3a5964">按页裁剪未播解码尾块 + 远端副本 Lease 窗口续租</text>
  <rect x="602" y="162" width="314" height="48" rx="8" fill="#ffffff" stroke="#b3d0e8"/>
  <text x="614" y="182" font-size="12.5" font-weight="650" fill="#1a4970">SHM 定向 replica_id FIFO 唤醒 + 隔离故障半径</text>
  <text x="614" y="199" font-size="11" fill="#3a5964">消除多副本惊群；单副本异常仅迁移/清理受影响活跃会话</text>
  <rect x="602" y="220" width="314" height="42" rx="8" fill="#ffffff" stroke="#b3d0e8"/>
  <text x="614" y="245" font-size="12" font-weight="650" fill="#523783">ProcessEngine 补齐 ActionCapture 流式通道与原子失效栅栏</text>

  <line x1="212" y1="168" x2="250" y2="168" stroke="#0a7567" stroke-width="2.2" marker-end="url(#arr-t)"/>
  <line x1="544" y1="168" x2="582" y2="168" stroke="#0a7567" stroke-width="2.2" marker-end="url(#arr-t)"/>
</svg>"""


BLUEPRINT_DUAL_SVG = """<svg viewBox="0 0 960 330" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Segoe UI,PingFang SC,sans-serif">
  <defs>
    <marker id="arr-d" viewBox="0 0 10 10" markerWidth="7" markerHeight="7" refX="9" refY="5" orient="auto">
      <path d="M0 0L10 5L0 10Z" fill="#2c698d"/>
    </marker>
  </defs>
  <rect x="12" y="14" width="936" height="302" rx="14" fill="#ffffff" stroke="#d8e5e7"/>
  <text x="28" y="39" font-size="13" font-weight="700" fill="#204f6b">双栈收口与多前端扩展路径：共享 L7 会话路由 + 统一 DuplexOmni 内核</text>

  <rect x="28" y="64" width="206" height="208" rx="12" fill="#f2f7fa" stroke="#9ec0d4"/>
  <text x="44" y="90" font-size="13.5" font-weight="700" fill="#1b4d6b">L7 Gateway / 粘性路由</text>
  <text x="44" y="114" font-size="12" fill="#3a5966">1. 新建会话：按前端剩余槽位</text>
  <text x="44" y="132" font-size="12" fill="#3a5966">   加权路由（替代 SO_REUSEPORT）</text>
  <text x="44" y="160" font-size="12" fill="#3a5966">2. session.resume：解码</text>
  <text x="44" y="178" font-size="12" fill="#3a5966">   owner_frontend_id 直达原宿主</text>
  <text x="44" y="206" font-size="12" fill="#3a5966">3. 协议自适应：/v1/realtime 与</text>
  <text x="44" y="224" font-size="12" fill="#3a5966">   /v1/live/sessions 共用同一后端</text>
  <text x="44" y="252" font-size="11.5" font-weight="650" fill="#0a6b5e">解禁 7/10 模型多前端扩展！</text>

  <rect x="278" y="64" width="300" height="94" rx="11" fill="#134746"/>
  <text x="294" y="90" font-size="13.5" font-weight="700" fill="#ffffff">Frontend #0 (api_server worker 0)</text>
  <text x="294" y="111" font-size="12" fill="#c9ece3">RealtimeAdapter + LiveAdapter → DuplexOmni</text>
  <text x="294" y="130" font-size="11.5" fill="#9de0d1">拥有 Replica Group 0, 2 · 本地 EventJournal</text>

  <rect x="278" y="178" width="300" height="94" rx="11" fill="#1c5a63"/>
  <text x="294" y="204" font-size="13.5" font-weight="700" fill="#ffffff">Frontend #1 (api_server worker 1)</text>
  <text x="294" y="225" font-size="12" fill="#cdeaf0">RealtimeAdapter + LiveAdapter → DuplexOmni</text>
  <text x="294" y="244" font-size="11.5" fill="#a8dae6">拥有 Replica Group 1, 3 · 本地 EventJournal</text>

  <rect x="624" y="64" width="304" height="94" rx="11" fill="#ebf6f2" stroke="#7fb9a6"/>
  <text x="640" y="90" font-size="13.5" font-weight="700" fill="#0c5548">Replica Group 0 / 2 (GPU 0, 2)</text>
  <text x="640" y="112" font-size="12" fill="#2d5259">Stage 0 (MRv2) → Stage 1 (K25) → Stage 2×2</text>
  <text x="640" y="132" font-size="11.5" fill="#4f6c75">定向 SHM FIFO · 统一 Warmup 就绪栅栏</text>

  <rect x="624" y="178" width="304" height="94" rx="11" fill="#eef4fc" stroke="#8eb3d6"/>
  <text x="640" y="204" font-size="13.5" font-weight="700" fill="#1e4d73">Replica Group 1 / 3 (GPU 1, 3)</text>
  <text x="640" y="226" font-size="12" fill="#2d5259">Stage 0 (MRv2) → Stage 1 (K25) → Stage 2×2</text>
  <text x="640" y="246" font-size="11.5" fill="#4f6c75">单组异常降级摘除，不波及健康前端</text>

  <line x1="234" y1="120" x2="274" y2="112" stroke="#2c698d" stroke-width="2" marker-end="url(#arr-d)"/>
  <line x1="234" y1="210" x2="274" y2="222" stroke="#2c698d" stroke-width="2" marker-end="url(#arr-d)"/>
  <line x1="578" y1="111" x2="620" y2="111" stroke="#2c698d" stroke-width="2" marker-end="url(#arr-d)"/>
  <line x1="578" y1="225" x2="620" y2="225" stroke="#2c698d" stroke-width="2" marker-end="url(#arr-d)"/>
</svg>"""


def build_decision_html() -> str:
    main_html = f"""    <div class="intro">
      <div>
        <h1>架构决策 · 全双工统一框架的边界取舍</h1>
        <p class="u-sub">一套框架同时承载 10 族差异巨大的全双工模型：哪些必须收敛在引擎会话层，哪些必须下沉至插件与执行面，以及下一步演进路线。</p>
      </div>
      <p class="baseline">决策基线 <a href="{gh_commit()}" target="_blank" rel="noopener noreferrer"><code>{REV_SHORT}</code></a> · <time datetime="{AUDIT_DATE}">{AUDIT_DATE}</time></p>
    </div>

    <div class="verdict-strip">
      <div class="verdict-card">
        <b>已验证成立的设计主干</b>
        <p>以单主 <code>DuplexSessionRunner</code> + <code>DuplexFence</code> + <code>DuplexCapabilities</code> 能力驱动分支，成功以同一协议栈统一承载原生驻留（MiniCPM/PersonaPlex/Haru/Magenta）与托管轮次（Qwen3/Aura/JoyAI）两大阵营，且保持普通轮次栈零全双工代码侵入。</p>
      </div>
      <div class="verdict-card warn">
        <b>必须直面的结构性权衡</b>
        <p>驻留打断保住了低延迟与 KV 连续性，但制造了“KV 含未听文本”的漂移（P3）；独立 Live 栈换来了极简路径，却导致 MiniCPM/PersonaPlex 维护双份流式处理器（P2）；本地日志保住了断线零丢包，却堵死了 7/10 模型的多前端扩展（P1）。</p>
      </div>
      <div class="verdict-card plan">
        <b>下一阶段收敛方向</b>
        <p>SPI 拆分为 4 个正交 Trait 瘦身 12k 行会话核心（P8）；把 <code>/v1/live/sessions</code> 收口为 <code>DuplexOmni</code> 传输适配器；在 <code>window_kv</code> 落地 unit 级 KV 检查点回滚，并补齐粘性 Resume 路由与定向 SHM 唤醒。</p>
      </div>
    </div>

    <nav class="jump-links" aria-label="架构决策索引">
      <a href="#blueprint">目标架构蓝图</a>
      <a href="#adr-01">01 范式边界</a>
      <a href="#adr-02">02 打断与一致性</a>
      <a href="#adr-03">03 上下文长程管理</a>
      <a href="#adr-04">04 阶段拆合与优化</a>
      <a href="#adr-05">05 双栈收敛</a>
      <a href="#adr-06">06 SPI 拆分与路线</a>
    </nav>

    <section id="blueprint" class="bp-panel" aria-labelledby="bp-title">
      <div class="bp-head">
        <h2 id="bp-title">交互式架构蓝图 · 现状 vs 目标收敛</h2>
        <div class="chipset" role="group" aria-label="切换架构视图">
          <button type="button" data-bp="now" aria-pressed="true">现状边界与痛点</button>
          <button type="button" data-bp="target" aria-pressed="false">目标收敛架构</button>
          <button type="button" data-bp="dual" aria-pressed="false">双栈与多前端收口</button>
        </div>
      </div>
      <div class="bp-body">
        <div class="bp-view" data-bp-view="now">
          <div class="bp-svg-wrap">{BLUEPRINT_NOW_SVG}</div>
          <p class="bp-caption"><strong>现状核对：</strong>统一框架已完成 10 族模型接入并支撑了 MiniCPM K25、Qwen3 4 策略历史、RFC #10536 ActionCapture 等高阶特性，但核心痛点集中在：双栈割裂（P2）、12k 行单体与 55+ Hook（P8）、无 KV 回滚（P3）以及 7/10 模型无法多前端扩展（P1）。</p>
        </div>
        <div class="bp-view" data-bp-view="target" hidden>
          <div class="bp-svg-wrap">{BLUEPRINT_TARGET_SVG}</div>
          <p class="bp-caption"><strong>目标边界：</strong>会话核心仅持有“身份围栏、有界调度、账本与背压”，把模型特异逻辑收束至 4 个正交 Trait；通过 Unit 级 KV 检查点打通 <code>playback.ack</code> 闭环，并将 SHM 唤醒精确到目标 <code>replica_id</code>。</p>
        </div>
        <div class="bp-view" data-bp-view="dual" hidden>
          <div class="bp-svg-wrap">{BLUEPRINT_DUAL_SVG}</div>
          <p class="bp-caption"><strong>双栈与扩展路径：</strong>将 <code>/v1/live/sessions</code> 变为 <code>DuplexOmni</code> 上的轻量协议适配器，并在 <code>session_id</code> / <code>resume_token</code> 中编码 <code>owner_frontend_id</code> 配合 L7 粘性路由，即可在不引入跨进程共享内存日志的前提下，直接释放 7/10 模型的多前端水平扩展。</p>
        </div>
      </div>
    </section>

    <section id="adr-01" class="panel adr-sec" aria-labelledby="adr-01-title">
      <div class="adr-kicker">ADR-01 · 范式抽象与能力驱动分支</div>
      <h2 id="adr-01-title">为什么坚持“同一会话内核 + 能力标志分流”，既不为每模型重写服务，也不强行统一推理范式？</h2>
      <p class="adr-lead">上游 10 族模型横跨 4 种本质不同的推理循环（1s 单元原生、40–134ms 帧锁步、VAD/SmartTurn 托管轮次、多阶段主动判别）。强行把托管模型塞进驻留请求会破坏 Prefix/Prompt 语义，而各自造轮子则会重复实现租约、背压、重连补发与播放账本。</p>
      <div class="twocol">
        <article class="highlight">
          <h3>保留在框架层的公共不变量</h3>
          <ul>
            <li><strong>单主串行化：</strong>每会话独占 <code>DuplexSessionRunner</code> 邮箱与 <code>AppendAttempt</code> FIFO 链，杜绝并发命令竞态。</li>
            <li><strong>身份与围栏：</strong><code>DuplexFence(session_id, epoch, turn_id)</code> 跨所有模型统一隔离迟到输出。</li>
            <li><strong>协议与租约：</strong>三层 Realtime/Duplex 编解码、8 MiB <code>EventJournal</code>、30s 断线宽限期与输入时钟确认。</li>
          </ul>
        </article>
        <article>
          <h3>下沉给插件与能力的正交差异</h3>
          <ul>
            <li><code>supports_core_resumable_request</code> + <code>supports_model_native_turn_policy</code> 决定驻留续写 vs 每轮新建请求。</li>
            <li><code>chunk_period_ms</code> 与 <code>input_audio_channels</code> 抽象 40ms 立体声（Magenta）到 1000ms 单声道（MiniCPM）。</li>
            <li><code>tool_mode</code>（<code>none</code> / <code>declared</code> / <code>delegate_only</code>）解耦工具格式与续答时机。</li>
          </ul>
        </article>
      </div>
      <details class="repro">
        <summary>核查依据 · DuplexCapabilities 47 项能力与 10 族插件分发</summary>
        <div class="repro-body">
          框架全部控制流以 {gh_blob("vllm_omni/engine/duplex/config.py#L115-L296", "DuplexCapabilities")} 和 {gh_blob("vllm_omni/engine/duplex/plugin.py#L614-L636", "deployment_capabilities")} 为唯一真源；详见 <a href="./models.html#ecosystem">模型对照 · 10 族插件全景矩阵</a>。
        </div>
      </details>
    </section>

    <section id="adr-02" class="panel adr-sec" aria-labelledby="adr-02-title">
      <div class="adr-kicker">ADR-02 · 打断语义、延迟与 KV 一致性</div>
      <h2 id="adr-02-title">驻留打断（保 KV）vs 换 Epoch 重建（保播放一致性）：边界应如何选择？</h2>
      <p class="adr-lead">打断是全双工最难的工程问题：快（不重算 prefill）与准（KV 不含用户未听内容）天然冲突。实测代码中，连继承自 MiniCPM-o 4.5 的 <strong>Realtime-Venus</strong> 与 <strong>Sage-Interaction</strong> 都显式覆盖 <code>interruption_payload() -&gt; None</code> 放弃了驻留打断，以换取工具取消时干净的 Epoch 边界。</p>
      <div class="twocol">
        <article class="highlight">
          <h3>路径 A：驻留打断（MiniCPM-o 4.5 默认）</h3>
          <p>保留 Stage 0 请求、<code>epoch</code> 与 KV，仅在输入链有序插入 <code>force_listen</code> 控制 unit；经 Stage 0 确认后推进 <code>model_turn_id</code>，下游重置 Talker KV 并丢弃旧 codec。</p>
          <ul>
            <li><strong>收益：</strong>零上下文重填、保留未凑满的 250ms 麦克风缓冲、首音延迟最低。</li>
            <li><strong>代价：</strong>Stage 0 KV 仍留存“已生成未播出”文本（<a href="./problems.html#p3">P3</a>）；且需与新加入的 <code>allow_speech_interruption</code> 语音门控让出协同工作。</li>
          </ul>
        </article>
        <article class="caution">
          <h3>路径 B：换 Epoch + 重建/校准（Qwen3 / Venus / Sage）</h3>
          <p>直接中止在途 Stage 0/1/2 请求并递增 <code>epoch</code>，通过 <code>DuplexFence</code> 一刀切隔离旧输出；Qwen3 结合 <code>playback.ack</code>、<code>item.truncate</code> 与 160ms 安全边际的 ASR/Token-Rate 校准重渲染权威历史。</p>
          <ul>
            <li><strong>收益：</strong>历史与实际已听内容严格对齐，工具状态机与取消边界极清晰。</li>
            <li><strong>代价：</strong>下轮需重新 Prefill（或依赖 MiniCPM 10s/32 窗口交接池，<a href="./problems.html#p4">P4</a>），校准受 1000ms 超时预算约束。</li>
          </ul>
        </article>
      </div>
      <details class="repro">
        <summary>核查依据 · 两条路径实现与演进方案（Unit 级 KV 检查点回滚）</summary>
        <div class="repro-body">
          驻留打断位于 {gh_blob("vllm_omni/engine/duplex/session/runner.py#L3089-L3126", "runner.py:3089–3126")} 与 {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/stage0.py#L937-L966", "stage0.py:937–966")}；Venus/Sage 主动关闭见 {gh_blob("vllm_omni/model_executor/models/realtime_venus/duplex.py#L103-L105", "realtime_venus/duplex.py:103–105")} 与 {gh_blob("vllm_omni/model_executor/models/sage_interaction/duplex/plugin.py#L231-L232", "sage_interaction/plugin.py:231–232")}。
          <strong>演进目标：</strong>为驻留模型补充“基于 unit 粒度的 KV 尾页裁剪”（复用 <code>window_kv.py</code> 已有块表回收），在 <code>playback.ack</code> 确认未播段时回退 Stage 0 KV 至最后已播 unit，消除快与准的二选一。
        </div>
      </details>
    </section>

    <section id="adr-03" class="panel adr-sec" aria-labelledby="adr-03-title">
      <div class="adr-kicker">ADR-03 · 长会话上下文管理</div>
      <h2 id="adr-03-title">Paged KV 原地 RoPE 重锚 vs 权威历史四策略：各自适用什么场景？</h2>
      <p class="adr-lead">长时对话同时面临显存上限与多模态保真度矛盾。vLLM-Omni 在两个阵营分别演化出了代表性解法：MiniCPM 的底层零拷贝 KV 滑窗，与 Qwen3 的上层可插拔 <code>QwenHistoryPolicy</code>。</p>
      <div class="twocol">
        <article class="highlight">
          <h3>MiniCPM-o 4.5：Paged KV 原地压缩（<code>basic</code> / <code>context</code>）</h3>
          <ul>
            <li><strong><code>basic</code>（默认）：</strong>超 8000 回落至 6000；单 KV 管理器 + 标准 RoPE + 页对齐整 unit 时，直接释放中间物理块并对保留 Key 做 <code>-delta</code> 逆旋转，<strong>零重算 Prefill</strong>。</li>
            <li><strong><code>context</code>：</strong>保留最近 24 个 unit + 最多 500 token 的模型生成文本 <code>previous</code>，全量重建 embedding；适合需要跨超长对话保留关键结论的场景，但<strong>不保留用户未复述原始语音细节</strong>。</li>
          </ul>
        </article>
        <article>
          <h3>Qwen3-Omni：4 种可配置 <code>QwenHistoryPolicy</code></h3>
          <ul>
            <li><strong><code>full_history</code>（新默认）：</strong>全量原始消息与音视频，渲染一次后校验真实展开 token，超限直接抛可恢复 <code>input_capacity_exceeded</code>（不静默丢历史，完整保留工具锚点）。</li>
            <li><strong><code>recent</code> / <code>bounded_recent</code>：</strong>前者保留旧 16 消息/4 音频/8 图像窗口与 L1 媒体视图；后者按预算逐整轮裁剪（禁用工具）。</li>
            <li><strong><code>incremental</code>：</strong>后台辅助 Thinker 异步压缩旧对话与视觉帧（每 8 帧一摘要、5 中期合 1 长期），源删除时自动失效派生摘要。</li>
          </ul>
        </article>
      </div>
      <details class="repro">
        <summary>核查依据 · WindowKV 逆旋转与 QwenHistoryPolicy 源码</summary>
        <div class="repro-body">
          MiniCPM 逆旋转见 {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_plan.py#L203-L238", "window_plan.py:203–238")} 与 {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/duplex/window_kv.py#L484-L505", "window_kv.py:484–505")}；Qwen3 策略定义见 {gh_blob("vllm_omni/model_executor/models/qwen3_omni/duplex/history_policy.py#L647-L784", "history_policy.py:647–784")} 与 {gh_blob("docs/design/fullduplex.md#L238-L300", "fullduplex.md:238–300")}。
        </div>
      </details>
    </section>

    <section id="adr-04" class="panel adr-sec" aria-labelledby="adr-04-title">
      <div class="adr-kicker">ADR-04 · 执行面阶段拆合与高并发优化</div>
      <h2 id="adr-04-title">何时拆多阶段（MiniCPM / Qwen3 / Aura），何时合单阶段（Haru / Magenta）？</h2>
      <p class="adr-lead">12 月上游演进给出了极其清晰的物理规律：<strong>帧频越高、每步计算越轻，跨阶段 SHM + IPC 跳转的相对开销越致命</strong>。</p>
      <div class="twocol">
        <article class="highlight">
          <h3>适合拆 3–5 阶段的场景（1s Unit / 轮次级）</h3>
          <ul>
            <li>Thinker（LLM）、Talker（Codec AR）与 Code2Wav（声码器）计算特征与显存配比迥异，拆分后可独立扩副本（如 MiniCPM H200 将 Stage 2 扩至 4 副本 + <code>reference</code> 路由）。</li>
            <li>配合 <strong>CUDA MPS 共卡</strong> + <strong>K25 多帧 Talker</strong>（单步直出 25 帧对齐 1 个 Code2Wav chunk）+ <strong>Vocoder CUDA Graph</strong>，可把 1s 单元流水线的跨阶段摊销降到极低。</li>
            <li>纯文本场景通过独立 Thinker-only 管线物理裁掉下游阶段，并跳过 <code>llm2tts</code> D2H 拷贝（PR #10814）。</li>
          </ul>
        </article>
        <article>
          <h3>必须合单阶段的场景（40–134ms 高频锁步）</h3>
          <ul>
            <li><strong>Magenta RealTime 3（25 Hz / 40ms）：</strong>将音频编码器、Transformer、12 码本 Depthformer 与 SpectroStream 解码器全部留在 Stage 0，单次模型内 CUDA Graph（<code>mrt3_graph_sizes: [1..4]</code>）完成整帧，避免 25 Hz 跨进程 SHM 抖动。</li>
            <li><strong>Haru（7.5 Hz / 134ms）：</strong>AR + MeanFlow + VibeVoice 同在 Stage 0 执行，TP=4 下单集群支持 <strong>128 并发会话</strong>，零连接器开销。</li>
          </ul>
        </article>
      </div>
      <details class="repro">
        <summary>核查依据 · K25 合同、Code2Wav 多副本与单阶段管线声明</summary>
        <div class="repro-body">
          K25 契约见 {gh_blob("vllm_omni/model_executor/models/minicpmo_4_5/talker_kstep_contract.py#L35-L72", "talker_kstep_contract.py")} 与 {gh_blob("vllm_omni/deploy/minicpmo_4_5.yaml#L220-L252", "minicpmo_4_5.yaml:220–252")}；单阶段管线见 {gh_blob("vllm_omni/model_executor/models/haru/pipeline.py#L18-L38", "haru/pipeline.py")} 与 {gh_blob("vllm_omni/model_executor/models/magenta_realtime_3/pipeline.py#L13-L39", "magenta_realtime_3/pipeline.py")}。
        </div>
      </details>
    </section>

    <section id="adr-05" class="panel adr-sec" aria-labelledby="adr-05-title">
      <div class="adr-kicker">ADR-05 · 双服务栈收敛</div>
      <h2 id="adr-05-title"><code>/v1/realtime</code>（<code>DuplexOmni</code>）与 <code>/v1/live/sessions</code>（<code>AsyncOmni</code>）的收敛决策</h2>
      <p class="adr-lead">PR #9220 引入 <code>/v1/live/sessions</code> 时，为快速交付在 <code>AsyncOmni</code> 侧新建了 <code>LiveSessionHandler</code> + <code>ResumableRequestDriver</code>，结果导致同一部署无法同时暴露两个端点，且 MiniCPM-o 4.5 与 PersonaPlex 都出现了双份流式处理器。</p>
      <div class="twocol">
        <article class="caution">
          <h3>现状双栈成本</h3>
          <ul>
            <li>每个同时支持 Realtime 与 Live 的模型都要写两套编码器/采样约束（如 <code>minicpmo_4_5/duplex/*</code> 与 <code>minicpmo_4_5/live/*</code>）。</li>
            <li>Live 协议缺副本组编排、缺 <code>ProcessDuplexEngineClient</code> GIL 隔离、缺统一 <code>SessionPerfLedger</code> 观测指标。</li>
          </ul>
        </article>
        <article class="highlight">
          <h3>收敛决策：Live 降维为传输适配层</h3>
          <ul>
            <li>保留 <code>/v1/live/sessions</code> 精简线缆契约（6 客户端事件、零回放账本、<code>mute/unmute</code>），但其底层直接驱动 <code>DuplexOmni.open_session</code>（开启轻量化配置：禁 <code>EventJournal</code>、禁 <code>HistoryCalibration</code>）。</li>
            <li>单套部署即可按需同时挂载 <code>/v1/realtime</code> 与 <code>/v1/live/sessions</code>，彻底删除模型侧重复的 <code>live/</code> 目录。</li>
          </ul>
        </article>
      </div>
    </section>

    <section id="adr-06" class="panel adr-sec" aria-labelledby="adr-06-title">
      <div class="adr-kicker">ADR-06 · 模块拆分与分阶段演进路线</div>
      <h2 id="adr-06-title">拆解 12,292 行会话核心与 55+ Hook SPI：三阶段可执行路线图</h2>
      <p class="adr-lead">将 <a href="./problems.html">架构评审 P1–P8</a> 映射为互不阻塞的三期工程交付，每一期均可在现有全双工单测集上独立验收。</p>
      <div class="roadmap-grid">
        <div class="phase-card">
          <h3><span class="badge badge-teal">P0 · 止血与契约校准</span></h3>
          <ul>
            <li><strong>修复 P7：</strong>在 <code>RealtimeVenus</code> 与 <code>SageInteraction</code> 显式覆写 <code>supports_action_capture=False</code>；用脚本从 10 插件自动生成文档能力矩阵。</li>
            <li><strong>修复 P6 探针与唤醒：</strong><code>/health</code> 校验 <code>duplex_frontend_group_count &gt; 0</code>；SHM <code>_wake_receiver</code> 改按目标 <code>replica_id</code> 定向唤醒 FIFO。</li>
            <li><strong>修复 P4 断崖：</strong>将 <code>InputClock</code> 256 事件硬清空改为有界滑窗 + 显式错误上报。</li>
          </ul>
        </div>
        <div class="phase-card">
          <h3><span class="badge badge-blue">P1 · SPI 正交化与双栈收口</span></h3>
          <ul>
            <li><strong>修复 P8：</strong>将 <code>DuplexModelPlugin</code> 拆为 4 个正交 Trait（<code>ResumableUnit</code> / <code>HistoryPolicy</code> / <code>ToolLifecycle</code> / <code>ActionCapture</code>），将 <code>runner.py</code> 按输入/打断/输出状态机解耦。</li>
            <li><strong>修复 P2：</strong><code>/v1/live/sessions</code> 迁至 <code>DuplexOmni</code> 轻量传输适配器，消除 MiniCPM 与 PersonaPlex 双份 <code>live/</code> 处理器。</li>
            <li><strong>修复 P5：</strong>为 <code>_mailbox</code> 增设多优先级有界水位，慢消费场景降级为取消旧轮而非击杀整条会话。</li>
          </ul>
        </div>
        <div class="phase-card">
          <h3><span class="badge badge-purple">P2 · 多前端扩展与 KV 回滚</span></h3>
          <ul>
            <li><strong>修复 P1：</strong><code>resume_token</code> 编码 <code>owner_frontend_id</code> + 配合 L7 粘性路由与容量探针，解锁 7/10 模型在 <code>api_server_count &gt; 1</code> 下的水平扩展。</li>
            <li><strong>修复 P3：</strong>在 <code>window_kv.py</code> 落地 unit 边界 KV 检查点回退，打通 <code>playback.ack</code> → Stage 0 KV 裁剪闭环。</li>
            <li><strong>修复 P4 / P6：</strong>为远端 Stage 0 副本引入显式 Lease 窗口续租；为 <code>ProcessDuplexEngineClient</code> 补齐 ActionCapture 旁路。</li>
          </ul>
        </div>
      </div>
    </section>"""

    extra_body = """<script>(() => {
  'use strict';
  const buttons = [...document.querySelectorAll('[data-bp]')];
  const views = [...document.querySelectorAll('[data-bp-view]')];
  function select(id) {
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.bp === id)));
    views.forEach(v => { v.hidden = v.dataset.bpView !== id; });
  }
  buttons.forEach(b => b.addEventListener('click', () => select(b.dataset.bp)));
})();</script>"""

    return wrap_page(
        title="vLLM-Omni 全双工 · 架构决策",
        screen="decision",
        extra_css=DECISION_CSS,
        main_html=main_html,
        extra_body_html=extra_body,
    )
