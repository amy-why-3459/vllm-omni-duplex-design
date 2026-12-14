"""Generator for index.html (架构全景)."""

from __future__ import annotations

from .chrome import (
    AUDIT_DATE,
    DESIGN_REPO,
    REV,
    REV_SHORT,
    UPSTREAM_REPO,
    gh_blob,
    gh_commit,
    wrap_page,
)

INDEX_CSS = """
.grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.overall, #interfaces .grid { grid-template-columns: minmax(0, 1fr); }
#components .chart:last-child:nth-child(odd) { grid-column: 1 / -1; }
.chart { margin: 0; display: flex; flex-direction: column; overflow: hidden; }
.chart-head, .dialog-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 11px 14px; background: #fff; }
.chart-head h3 { font-size: 15.5px; color: #12333b; }
.chart .button, .dialog-head .button { background: #f5f9f9; border: 1px solid #dfe9ea; color: #215555; border-radius: 9px; padding: 3px 10px; font-size: 13px; font-weight: 560; }
.chart .button:hover, .dialog-head .button:hover { background: #def3ed; }
.chart:focus { outline: none; }
.diagram-hint { color: var(--muted); font-size: 13px; margin-top: 2px; }
.diagram-link { cursor: pointer; }
.diagram-link .flowchart-link { stroke: #18796b !important; }
.diagram-link .edgeLabel text { text-decoration: underline; text-underline-offset: 3px; }
.diagram-link:is(:hover, :focus-visible) :is(.label-container, .cluster > rect, .flowchart-link) {
  stroke: #1e7491 !important;
  stroke-width: 2.5px !important;
}
.diagram-link .edge-hit { fill: none; stroke: transparent; stroke-width: 18px; vector-effect: non-scaling-stroke; pointer-events: stroke; }
.interface-chart { display: block; }
.interface-chart > summary { cursor: pointer; padding: 12px 15px; color: var(--green); font-size: 15.5px; font-weight: 650; }
.interface-chart > summary:hover, .interface-chart[open] > summary { background: #edf6f3; }
.interface-actions { justify-content: flex-end; padding-block: 6px; border-top: 1px solid #edf3f4; }
.graph {
  display: grid;
  place-items: center;
  flex: 1;
  min-width: 0;
  min-height: 150px;
  padding: 16px 12px;
  border-top: 1px solid #e4edef;
  background: var(--surface) radial-gradient(circle, #cad9dc .9px, transparent 1px) 4px 3px / 17px 17px;
}
.graph > svg, .graph > img { display: block; height: auto; max-width: 100%; }
.graph.wide-graph { display: block; overflow: auto; overscroll-behavior-inline: contain; }
.wide-graph > svg { margin-inline: auto; max-width: max(100%, 960px); }
.overall .graph { padding-block: 22px; }
.graph-message, .empty, .reference { color: var(--muted); font-size: 13px; }
.section-heading { display: flex; align-items: baseline; justify-content: space-between; flex-wrap: wrap; gap: 0 14px; }
.section-heading > a { font-size: 13.5px; text-decoration: none; font-weight: 600; margin-bottom: 10px; }
.section-heading > a:hover { text-decoration: underline; }
.chart-sources { display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 13px; padding: 7px 14px; border-top: 1px solid #e7eff0; color: var(--muted); font-size: 12.5px; background: #fcfefe; }
.chart-sources a { color: var(--green); text-decoration: none; }
.chart-sources a:hover { text-decoration: underline; }
.chart-sources summary { padding: 0; background: transparent; color: var(--green); font-size: inherit; font-weight: 500; cursor: pointer; }
.chart-sources > details[open] { flex-basis: 100%; margin-top: 4px; }
.chart-sources > details[open] a { display: inline-block; margin-inline-end: 12px; overflow-wrap: anywhere; }
#views > .grid > .chart:nth-child(n+3) { grid-column: 1 / -1; }
.view-notes { margin-top: 12px; display: grid; gap: 10px; }
.view-notes details, details.view-notes { border: 1px solid #dfe9eb; border-radius: 14px; background: #fff; box-shadow: var(--s-shadow); min-width: 0; overflow: hidden; }
.view-notes summary { padding: 11px 15px; color: var(--green); font-weight: 640; cursor: pointer; font-size: 14.5px; }
.view-notes summary:hover { background: #f3f9f7; }
.view-content { padding: 0 15px 15px; border-top: 1px solid #edf3f4; }
.view-content p { font-size: 14px; color: #355059; margin-top: 10px; }
.scene-links p { margin-top: 7px; }
.scene-links strong { display: inline-block; min-width: 72px; color: #12363e; }

dialog#help-dialog, dialog#zoom-dialog {
  width: min(560px, calc(100% - 24px));
  max-height: calc(100% - 24px);
  padding: 0;
  overflow: auto;
  color: var(--ink);
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 16px;
  box-shadow: 0 16px 64px #112d353d;
}
dialog#zoom-dialog { width: min(1340px, calc(100% - 24px)); }
dialog::backdrop { background: #112d3560; backdrop-filter: blur(3px); }
.dialog-head { border-bottom: 1px solid var(--line); }
.help { padding: 16px; font-size: 14px; line-height: 1.7; }
.help p + p { margin-top: 9px; }
.zoom .graph { border-top: 0; }
.zoom .graph > svg { width: 100%; max-height: 74dvh; }
.zoom .wide-graph > svg { width: auto; max-width: none; max-height: none; }
.reference { padding: 9px 14px; border-top: 1px solid var(--line); }

@media (max-width: 760px) {
  .grid { grid-template-columns: minmax(0, 1fr); }
  .graph, .overall .graph { padding: 12px 6px; }
}
"""


def build_index_html(mermaid_js: str) -> str:
    main_html = f"""    <div class="page-intro">
      <div>
        <h1>架构全景</h1>
        <p class="overview-path">客户端流式输入 → 三层 Realtime/Duplex 协议 → 单主 Session Runner &amp; 账本 → 10 族模型插件 SPI → MRv2 多阶段流式执行面</p>
      </div>
      <p class="baseline">代码基线 <a href="{gh_commit()}" target="_blank" rel="noopener noreferrer"><code>{REV_SHORT}</code></a> · <time datetime="{AUDIT_DATE}">{AUDIT_DATE}</time> · 10 族全双工插件</p>
    </div>

    <p class="baseline">专题入口 · <a href="./models.html#deep-compare">MiniCPM-o 4.5 vs Qwen3-Omni</a> · <a href="./models.html#minicpm-delta">K25 与 ActionCapture 演进</a> · <a href="./problems.html">架构评审 P1–P8</a> · <a href="./decision.html">架构决策 ADR</a></p>

    <nav class="chart-nav" aria-label="本页图集">
      <a href="#overall">全景</a>
      <a href="#modules">6 大模块</a>
      <a href="#components">7 大核心组件</a>
      <a href="#views">架构视图</a>
      <a href="#interfaces">时序与场景</a>
      <button type="button" id="refresh-help" class="button refresh">维护图集</button>
    </nav>

    <section id="overall" data-chart-section aria-label="整体架构">
      <div class="grid overall"></div>
    </section>

    <section id="modules" data-chart-section aria-labelledby="modules-title">
      <h2 id="modules-title" class="section-title">模块</h2>
      <div class="grid"></div>
    </section>

    <section id="components" data-chart-section aria-labelledby="components-title">
      <h2 id="components-title" class="section-title">核心组件</h2>
      <div class="grid"></div>
    </section>

    <section id="views" data-chart-section aria-labelledby="views-title">
      <h2 id="views-title" class="section-title">架构视图</h2>
      <div class="grid"></div>
      <div class="view-notes">
        <details id="development">
          <summary>开发视图 · 包层级与静态依赖边界</summary>
          <div class="view-content">
            <p>框架刻意保持“通用轮次栈零全双工侵入”，全部会话与状态机由 <code>engine/duplex/</code> 独占，各模型通过 <code>model_executor/models/*/duplex/</code> 插件包接入。</p>
            <div class="table-scroll" tabindex="0" role="region" aria-label="包依赖表">
              <table class="wide">
                <thead><tr><th scope="col">层级 / 包路径</th><th scope="col">核心职责</th><th scope="col">仓内依赖</th></tr></thead>
                <tbody>
                  <tr><th scope="row"><code>vllm_omni/protocol/{'{realtime,duplex}'}</code></th><td>运行时无关的三层线缆编解码（19 命令、事件与 77 错误码）</td><td>无引擎依赖（可被其他 Realtime 表面复用）</td></tr>
                  <tr><th scope="row"><code>vllm_omni/entrypoints/duplex*</code> + <code>openai/live</code></th><td>WS 路由门禁、Warmup 屏障、EventJournal、DuplexOmni / Live 双入口</td><td><code>protocol</code>、<code>engine/duplex</code>、<code>config</code></td></tr>
                  <tr><th scope="row"><code>vllm_omni/engine/duplex*</code></th><td>DuplexOmniEngine、DuplexOrchestrator、ProcessEngine、SessionManager/Runner/Ledgers、VAD/SmartTurn、Plugin SPI</td><td><code>protocol</code>、<code>engine/orchestrator</code>、<code>stage_pool</code>、<code>config</code></td></tr>
                  <tr><th scope="row"><code>vllm_omni/model_executor/models/*/duplex</code></th><td>10 族模型插件（切块、占位预算、DataPlane、滑窗 KV / 历史策略 / 工具拼接）</td><td><code>engine/duplex/plugin</code>、<code>model_executor/common/duplex</code></td></tr>
                  <tr><th scope="row"><code>vllm_omni/core/sched</code> &amp; <code>worker</code> &amp; <code>connectors</code></th><td>MRv2 调度器（投机跳过、ActionCapture 透传）、Talker CUDA Graph、SHM Connector</td><td>vLLM 主干引擎与共享内存传输</td></tr>
                </tbody>
              </table>
            </div>
            <p class="evidence-links">{gh_blob("docs/design/fullduplex.md", "框架总设计 docs/design/fullduplex.md")} · {gh_blob("vllm_omni/engine/duplex/plugin.py#L538-L1066", "DuplexModelPlugin SPI")} · {gh_blob("vllm_omni/protocol/duplex/commands.py#L51-L162", "三层命令定义")}</p>
          </div>
        </details>

        <details id="process-domains">
          <summary>物理视图 · 部署拓扑、硬件与进程约束</summary>
          <div class="view-content">
            <div class="table-scroll" tabindex="0" role="region" aria-label="部署与硬件矩阵">
              <table class="wide">
                <thead><tr><th scope="col">部署形态</th><th scope="col">代表配置</th><th scope="col">设备与副本</th><th scope="col">并发 / KV / 关键约束</th></tr></thead>
                <tbody>
                  <tr><th scope="row">MiniCPM 单卡默认</th><td>{gh_blob("vllm_omni/deploy/minicpmo_4_5.yaml", "minicpmo_4_5.yaml")}</td><td>1 GPU · <code>cuda_mps: true</code> · S0/S1×1 + S2×2</td><td><code>max_sessions=16</code>；S0 8GiB + FULL Graph；S1 4GiB + <strong>K25</strong>；S2 <code>reference</code> 路由；NPU 上 K16 / 32 帧</td></tr>
                  <tr><th scope="row">MiniCPM 单 H200</th><td>{gh_blob("vllm_omni/deploy/minicpmo_4_5_duplex_h200.yaml", "minicpmo_4_5_duplex_h200.yaml")}</td><td>1×H200 · S2 扩至 4 副本</td><td>启用增量 Fbank、视觉/音频编码器 CUDA Graph、CFM 编码器 Graph 与槽池</td></tr>
                  <tr><th scope="row">MiniCPM 纯文本</th><td>{gh_blob("vllm_omni/deploy/minicpmo_4_5_duplex_thinker_only.yaml", "minicpmo_4_5_duplex_thinker_only.yaml")}</td><td>仅 Stage 0 · <code>async_chunk: false</code></td><td><code>max_sessions=16</code>；跳过 <code>llm2tts</code> 隐状态 D2H 拷贝（PR #10814）</td></tr>
                  <tr><th scope="row">Qwen3-Omni 双卡</th><td>{gh_blob("vllm_omni/deploy/qwen3_omni_duplex.yaml", "qwen3_omni_duplex.yaml")}</td><td>GPU 0 (Thinker) + GPU 1 (Talker+Code2Wav)</td><td>默认 <code>max_sessions=1</code>；<code>cuda_mps: false</code>；关闭 prefix cache；<code>codec_chunk_ramp: [1..25]</code></td></tr>
                  <tr><th scope="row">单阶段锁步模型</th><td>{gh_blob("vllm_omni/deploy/haru_122b.yaml", "haru_122b.yaml")} · {gh_blob("vllm_omni/deploy/magenta_realtime_3.yaml", "magenta_realtime_3.yaml")}</td><td>仅 Stage 0 · 零 SHM 跳转</td><td>Haru-122B TP=4 可达 <code>max_sessions=128</code>；Magenta 48kHz 立体声 25Hz 模型内 CUDA Graph</td></tr>
                  <tr><th scope="row">Process Engine 隔离</th><td><code>--duplex-engine-backend-as-process</code></td><td>POSIX spawn 子进程 + socketpair + MsgPack</td><td>解放前端 GIL；严格 <code>session_only</code>（禁用 chat 与 <code>collect_action_records</code>）</td></tr>
                  <tr><th scope="row">多前端水平扩展</th><td><code>--api-server-count N</code></td><td><code>replica_policy=least_sessions</code> + 显式 <code>replica_groups</code></td><td>仅限 <code>supports_session_resume=False</code> 的 3 族模型（PersonaPlex / Haru / Magenta）；禁用分布式 stage 参数</td></tr>
                  <tr><th scope="row">OpenAI Live 独立栈</th><td>{gh_blob("vllm_omni/deploy/minicpmo_4_5_live.yaml", "minicpmo_4_5_live.yaml")} · {gh_blob("vllm_omni/deploy/personaplex_live.yaml", "personaplex_live.yaml")}</td><td><code>AsyncOmni</code>（非 <code>DuplexOmni</code>）· <code>api_server_count=1</code></td><td>路由 <code>/v1/live/sessions</code>；MiniCPM 8 会话 / 20GiB KV；无断线恢复、无 Barge-In 账本</td></tr>
                </tbody>
              </table>
            </div>
            <p class="evidence-links">{gh_blob("vllm_omni/entrypoints/openai/api_server.py#L2212-L2238", "多前端门禁")} · {gh_blob("vllm_omni/engine/duplex/process_engine.py#L408-L460", "ProcessDuplexEngineClient")} · {gh_blob("vllm_omni/engine/duplex/replica_placement.py#L42-L185", "副本组编排")}</p>
          </div>
        </details>
      </div>
    </section>

    <section id="interfaces" data-chart-section aria-labelledby="interfaces-title">
      <div class="section-heading">
        <h2 id="interfaces-title" class="section-title">时序与场景</h2>
        <a href="./interfaces.html">协议契约、SPI 与错误码 ↗</a>
      </div>
      <div class="grid"></div>
      <details id="scenarios" class="view-notes">
        <summary>按工程场景速查链路与源码</summary>
        <div class="view-content scene-links">
          <p><strong>建连与恢复</strong> <a href="#interfaces-01-session-lifecycle">建连、首包预热与断线补发</a> · <a href="#views-01-session-states">会话与轮次状态机</a> · <a href="./interfaces.html#ack-contracts">DuplexFence 契约</a></p>
          <p><strong>MiniCPM 原生</strong> <a href="#interfaces-02-minicpm-unit-flow">Unit 流转与 commit 确认</a> · <a href="#views-04-minicpm-pipeline">13 槽位预填与 K25 合成</a> · <a href="#components-06-window-kv">滑动 KV 与 RoPE 逆旋转</a> · <a href="./models.html#minicpm-delta">12 月演进明细</a></p>
          <p><strong>打断与回滚</strong> <a href="#interfaces-03-resident-interrupt">驻留打断 vs 换 Epoch 交接</a> · <a href="./problems.html#p3">P3 KV/播放漂移评审</a> · <a href="./decision.html#adr-02">ADR-02 打断边界取舍</a></p>
          <p><strong>Qwen3 托管</strong> <a href="#interfaces-04-qwen-turn-calibration">VAD/SmartTurn 打断与回放校准</a> · <a href="./models.html#topic-context">4 种历史策略对比</a> · <a href="#components-05-ledgers">回放与工具账本</a></p>
          <p><strong>评测与 RL</strong> <a href="#interfaces-05-input-clock-ack">输入时钟按序确认</a> · <a href="#interfaces-06-action-capture-tools">工具闭环与 RFC #10536 ActionCapture</a> · <a href="#components-07-input-clock-rl">策略对数概率旁路</a></p>
        </div>
      </details>
    </section>"""

    extra_body = f"""  <dialog id="help-dialog" aria-labelledby="help-title">
    <header class="dialog-head">
      <h2 id="help-title">维护图集</h2>
      <form method="dialog"><button class="button" autofocus>关闭</button></form>
    </header>
    <div class="help">
      <p>修改 <code>sources/</code> 下任意 <code>.mmd</code> 图源后，运行 <code>python3 scripts/refresh-design-atlas.py</code> 同步嵌入 <code>index.html</code>，再一并提交。</p>
      <p>CI 与本地均可运行 <code>python3 scripts/refresh-design-atlas.py --check</code> 校验一致性，并支持 <code>--verify-git /path/to/vllm-omni</code> 逐文件核对提交 SHA 与行号范围。</p>
      <p>全景图可点击跳转由 <code>sources/overall/01-system.mmd</code> 的 <code>%% link:</code> 行声明；每张卡片底部均可展开对应的上游源码依据。</p>
      <p><a href="{DESIGN_REPO}#维护图集" target="_blank" rel="noopener noreferrer">查看仓库维护说明 ↗</a></p>
    </div>
  </dialog>
  <dialog id="zoom-dialog" class="zoom" aria-labelledby="zoom-title">
    <header class="dialog-head">
      <h2 id="zoom-title"></h2>
      <form method="dialog"><button class="button" autofocus>关闭</button></form>
    </header>
    <div class="graph"></div>
    <p class="reference"></p>
  </dialog>
  <noscript><p class="help">请启用 JavaScript 以渲染 Mermaid 架构图。</p></noscript>
  <!-- Embedded by scripts/refresh-design-atlas.py -->
  <script id="chart-data" type="application/json">[]</script>
  <script id="diagram-runtime">{mermaid_js}</script>
  <script>
  (() => {{
    'use strict';
    const charts = JSON.parse(document.getElementById('chart-data').textContent);
    const zoom = document.getElementById('zoom-dialog');
    const zoomGraph = zoom.querySelector('.graph');
    let zoomedGraph = null;

    document.getElementById('refresh-help').addEventListener('click', () => {{
      document.getElementById('help-dialog').showModal();
    }});

    zoom.addEventListener('close', () => {{
      if (zoomedGraph && zoomGraph.firstElementChild) {{
        zoomedGraph.append(zoomGraph.firstElementChild);
        zoomedGraph.style.removeProperty('min-height');
      }}
      zoomedGraph = null;
    }});

    function zoomChart(chart, graph) {{
      if (!graph.firstElementChild) return;
      zoomedGraph = graph;
      graph.style.minHeight = graph.offsetHeight + 'px';
      zoomGraph.classList.toggle('wide-graph', graph.classList.contains('wide-graph'));
      zoomGraph.append(graph.firstElementChild);
      zoom.querySelector('h2').textContent = chart.title;
      zoom.querySelector('.reference').textContent = [chart.file, chart.revision?.slice(0, 8)].filter(Boolean).join('  ·  ');
      zoom.showModal();
      zoomGraph.scrollLeft = 0;
    }}

    const chartTheme = [
      'classDef neutral fill:#ffffff,stroke:#bfd1d4,color:#112d35;',
      'classDef control fill:#134746,stroke:#134746,color:#ffffff;',
      'classDef execution fill:#eaf4fe,stroke:#86b0d6,color:#1d4a6e;',
      'classDef knowledge fill:#e4f6ef,stroke:#7ab8a3,color:#0c5848;',
      'classDef decision fill:#fff1e6,stroke:#d29b75,color:#7c3d1c;',
      'classDef analysis fill:#f3eefc,stroke:#b29fd6,color:#543a82;'
    ].join('\\n');

    mermaid.initialize({{
      startOnLoad: false,
      securityLevel: 'strict',
      suppressErrorRendering: true,
      theme: 'base',
      themeVariables: {{
        fontFamily: '"Inter","Segoe UI","PingFang SC","Microsoft YaHei UI",sans-serif',
        fontSize: '14.5px',
        primaryColor: '#ffffff',
        primaryTextColor: '#112d35',
        primaryBorderColor: '#bfd1d4',
        lineColor: '#5c7d7c',
        edgeLabelBackground: '#f6f9fa',
        background: '#f6f9fa',
        actorBkg: '#ffffff',
        actorBorder: '#8db2b1',
        actorTextColor: '#134746',
        actorLineColor: '#9eb6b8',
        signalColor: '#486c6b',
        signalTextColor: '#112d35',
        noteBkgColor: '#fdf8eb',
        noteBorderColor: '#d1be98',
        labelBoxBkgColor: '#ffffff',
        labelBoxBorderColor: '#8db2b1',
        loopTextColor: '#134746'
      }},
      themeCSS: '.node .label-container {{ filter: drop-shadow(0 2px 2px #112d3512); }} .flowchart-link {{ stroke-linecap: round; }}',
      flowchart: {{ htmlLabels: false, useMaxWidth: false, curve: 'basis', nodeSpacing: 22, rankSpacing: 26, padding: 9 }},
      sequence: {{ useMaxWidth: false, mirrorActors: false, actorMargin: 36, width: 118, height: 36, messageMargin: 26, boxMargin: 10 }}
    }});

    function chartSources(chart) {{
      const footer = document.createElement('div');
      footer.className = 'chart-sources';
      const draft = document.createElement('a');
      draft.href = '{DESIGN_REPO}/blob/main/' + chart.file.split('/').map(encodeURIComponent).join('/');
      draft.target = '_blank';
      draft.rel = 'noopener noreferrer';
      draft.textContent = '图源';
      footer.append(draft);
      if (!chart.revision) return footer;

      const revision = document.createElement('a');
      revision.href = '{UPSTREAM_REPO}/commit/' + chart.revision;
      revision.target = '_blank';
      revision.rel = 'noopener noreferrer';
      revision.textContent = chart.revision.slice(0, 8);
      revision.setAttribute('aria-label', 'vllm-omni 源码基线 ' + chart.revision);
      footer.append(revision);

      if (chart.evidence?.length) {{
        const references = document.createElement('details');
        const label = document.createElement('summary');
        label.textContent = '实现依据 (' + chart.evidence.length + ')';
        references.append(label);
        for (const file of chart.evidence) {{
          const link = document.createElement('a');
          link.href = '{UPSTREAM_REPO}/blob/' + chart.revision + '/' + file;
          link.target = '_blank';
          link.rel = 'noopener noreferrer';
          link.textContent = file;
          references.append(link);
        }}
        footer.append(references);
      }}
      return footer;
    }}

    function createChart(chart, index) {{
      const expandable = chart.section === 'interfaces';
      const card = document.createElement(expandable ? 'details' : 'figure');
      const buttonMarkup = '<button type="button" class="button" disabled>放大</button>';
      card.className = expandable ? 'chart interface-chart' : 'chart';
      card.id = chart.id;
      card.tabIndex = -1;
      card.innerHTML = (expandable
        ? '<summary></summary><div class="chart-head interface-actions">' + buttonMarkup + '</div>'
        : '<figcaption class="chart-head"><h3></h3>' + buttonMarkup + '</figcaption>')
        + '<div class="graph"></div>';
      const title = card.querySelector(expandable ? 'summary' : 'h3');
      title.textContent = chart.title;
      title.id = 'chart-title-' + index;
      card.setAttribute('aria-labelledby', title.id);
      if (chart.section === 'overall' && chart.links?.length) {{
        const heading = document.createElement('div');
        const hint = document.createElement('p');
        hint.className = 'diagram-hint';
        hint.textContent = '点模块或组件看设计图，点带下划线的接口连线直达时序图';
        title.before(heading);
        heading.append(title, hint);
      }}
      const button = card.querySelector('button');
      button.setAttribute('aria-label', '放大 ' + chart.title);
      const graph = card.querySelector('.graph');
      if (expandable || chart.section === 'overall' || /^sequenceDiagram$/m.test(chart.data)) {{
        graph.classList.add('wide-graph');
        graph.tabIndex = 0;
        graph.setAttribute('role', 'region');
        graph.setAttribute('aria-labelledby', title.id);
      }}
      button.addEventListener('click', () => zoomChart(chart, graph));
      card.append(chartSources(chart));
      document.querySelector('#' + chart.section + ' .grid').append(card);
      return {{ card, button, graph }};
    }}

    function revealChart(hash, focus = false) {{
      if (!hash) return;
      const card = destinations.get(hash)?.card || document.getElementById(hash.slice(1));
      if (!card) return;
      for (let d = card.closest('details'); d; d = d.parentElement?.closest('details')) d.open = true;
      if (focus) card.focus({{ preventScroll: true }});
      card.scrollIntoView({{ block: 'start' }});
    }}

    function linkShape(shape, destination, description, focusable = true) {{
      const anchor = document.createElementNS(shape.namespaceURI, 'a');
      anchor.setAttribute('href', destination.hash);
      anchor.setAttribute('aria-label', description);
      anchor.setAttribute('tabindex', focusable ? '0' : '-1');
      anchor.classList.add('diagram-link');
      shape.before(anchor);
      anchor.append(shape);
      anchor.addEventListener('click', event => {{
        if (event.button || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
        event.preventDefault();
        const follow = () => {{
          location.hash = destination.hash;
          revealChart(destination.hash, true);
        }};
        if (zoom.open) {{
          zoom.addEventListener('close', follow, {{ once: true }});
          zoom.close();
        }} else {{
          follow();
        }}
      }});
      return anchor;
    }}

    function linkDiagram(svg, links) {{
      svg.setAttribute('role', 'group');
      const nodes = new Map(Array.from(svg.querySelectorAll('g.node, g.cluster'), node => {{
        const name = node.classList.contains('cluster') ? node.id : /^flowchart-(.+)-\\d+$/.exec(node.id)?.[1];
        return [name, node];
      }}));
      const paths = new Map(Array.from(svg.querySelectorAll('path.flowchart-link'), path => [
        path.getAttribute('data-id') || path.id, path
      ]));
      const labels = new Map(Array.from(svg.querySelectorAll('g.edgeLabel'), label => [
        label.getAttribute('data-id') || label.querySelector('[data-id]')?.getAttribute('data-id'), label
      ]));
      for (const {{ kind, name, target }} of links) {{
        const destination = destinations.get('#' + encodeURIComponent(target));
        const shape = (kind === 'node' ? nodes : paths).get(name);
        if (!destination || !shape) {{
          console.warn('图稿链接不可用', {{ kind, name, target }});
          continue;
        }}
        if (kind === 'node') {{
          linkShape(shape, destination, '查看设计图 · ' + destination.title);
          continue;
        }}
        const label = labels.get(name);
        const description = '查看时序图 · ' + destination.title + ' · ' + (label?.textContent?.trim() || name);
        const link = linkShape(shape, destination, description, !label);
        const hit = document.createElementNS(shape.namespaceURI, 'path');
        hit.setAttribute('d', shape.getAttribute('d'));
        hit.classList.add('edge-hit');
        link.append(hit);
        if (label) linkShape(label, destination, description);
      }}
    }}

    async function renderChart(chart, view, index) {{
      try {{
        if (chart.kind === 'image') {{
          const image = new Image();
          image.alt = chart.title;
          image.src = chart.data;
          await image.decode();
          view.graph.replaceChildren(image);
        }} else {{
          const definition = /^\\s*(?:flowchart|graph)\\s/m.test(chart.data)
            ? chart.data + '\\n' + chartTheme
            : chart.data;
          const {{ svg }} = await mermaid.render('design-' + index, definition);
          view.graph.innerHTML = svg;
          const diagram = view.graph.firstElementChild;
          diagram.setAttribute('aria-label', chart.title);
          if (chart.links?.length) linkDiagram(diagram, chart.links);
        }}
        view.button.disabled = false;
      }} catch (error) {{
        const message = document.createElement('p');
        message.className = 'graph-message';
        message.textContent = '图稿无法显示 · ' + chart.file;
        view.graph.replaceChildren(message);
        console.error(chart.file, error);
      }}
    }}

    const views = charts.map(createChart);
    const destinations = new Map(charts.map((chart, index) => {{
      const hash = '#' + encodeURIComponent(chart.id);
      return [hash, {{ hash, title: chart.title, card: views[index].card }}];
    }}));
    document.querySelectorAll('[data-chart-section]').forEach(section => {{
      section.hidden = !section.querySelector('.chart');
      const navLink = document.querySelector('.chart-nav a[href="#' + section.id + '"]');
      if (navLink) navLink.hidden = section.hidden;
    }});
    window.addEventListener('hashchange', () => revealChart(location.hash));
    const initialHash = location.hash;
    Promise.all(charts.map((chart, index) => renderChart(chart, views[index], index))).then(() => {{
      if (initialHash === location.hash) revealChart(initialHash);
    }});
  }})();
  </script>"""

    return wrap_page(
        title="vLLM-Omni 全双工 · 架构全景",
        screen="index",
        extra_css=INDEX_CSS,
        main_html=main_html,
        extra_body_html=extra_body,
    )
