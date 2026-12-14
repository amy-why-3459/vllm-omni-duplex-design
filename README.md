# vLLM-Omni Full-Duplex Design Atlas

[架构全景](https://amy-why-3459.github.io/vllm-omni-duplex-design/) · [接口契约](https://amy-why-3459.github.io/vllm-omni-duplex-design/interfaces.html) · [架构评审](https://amy-why-3459.github.io/vllm-omni-duplex-design/problems.html) · [架构决策](https://amy-why-3459.github.io/vllm-omni-duplex-design/decision.html) · [模型对照](https://amy-why-3459.github.io/vllm-omni-duplex-design/models.html)

> 核验基线：[vllm-project/vllm-omni @ `7b750f2e`](https://github.com/vllm-project/vllm-omni/commit/7b750f2e1a152a780f96cd788508a14fd1b29965)（2026-12-14）。
> 站点形态参考 [inferrsi-design](https://dong1017.github.io/inferrsi-design/)，五个页面均严格离线自包含（无外部 CDN 脚本、严格 CSP），内嵌 Mermaid 运行时与本地 `Ctrl K` 问答检索。

## 页面导航

- **`index.html`（架构全景）**：由 `sources/{overall,modules,components,views,interfaces}/*.mmd` 编译的 24 张交互式架构与时序图。全景图中的模块、组件节点与接口连线均可点击直达对应详图，每张卡片附带上游源码行号依据与放大模态框。
- **`interfaces.html`（接口契约）**：覆盖 `/v1/realtime`、`/v1/duplex`、`/v1/live/sessions` 与 Python SDK，梳理三层线缆协议（19 客户端命令）、`DuplexFence` 与四大确认契约（commit、`clock="input"`、`playback.ack`）、`DuplexModelPlugin` 7 必选 + 50+ 可选 Hook、47 项 `DuplexCapabilities` 及 77 个公开错误码。
- **`problems.html`（架构评审）**：基于源码实测核验的 8 项核心架构风险（`P1–P8`：多前端扩展受限、Realtime/Live 双栈割裂、KV 与播放历史漂移、跨 Epoch 窗口交接与 InputClock 256 断崖、无界 Mailbox 与会话致命背压、进程模式/SHM 惊群、能力继承泄漏与文档漂移、12k 行会话单体）及与 12 月 8 日基线文档的 7 项差异核对。
- **`decision.html`（架构决策）**：交互式现状/目标蓝图切换 + 6 项 ADR（范式边界、驻留打断 vs 换 Epoch、RoPE KV 重锚 vs Qwen 4 策略、多阶段拆合规律、双栈收敛、SPI 四正交 Trait 拆分与三期演进路线）。
- **`models.html`（模型对照）**：四维交互式深度对比 **MiniCPM-o 4.5（原生单元全双工）** 与 **Qwen3-Omni（托管轮次全双工）**，记录 MiniCPM-o 4.5 近期 6 项演进（K25、确认 Codec 账本、`allow_speech_interruption`、RFC #10536 ActionCapture、Thinker-only 免 D2H、`/v1/live/sessions`），并提供全部 10 族全双工插件的可筛选全景矩阵与专题卡片。

## 维护图集

- **仅更新 Mermaid 图稿**：编辑 `sources/` 下对应 `.mmd` 文件并保留文件名（已发布锚点由文件名生成）。每张图开头用 `%% title:`、`%% revision:`（40 位完整 commit SHA）与 `%% source:` 标明上游源码依据。
- **同步嵌入 `index.html`**：
  ```bash
  python3 scripts/refresh-design-atlas.py
  python3 scripts/refresh-design-atlas.py --check
  ```
- **核对上游源码路径与行号**：
  ```bash
  python3 scripts/refresh-design-atlas.py --verify-git /path/to/vllm-omni
  ```
- **全量重建五页 HTML**（修改 `scripts/site_src/*.py` 后运行；会自动从现有 `index.html` 复用内嵌 Mermaid 运行时）：
  ```bash
  python3 scripts/build_site.py
  ```

## 发布

仓库根目录直接包含 `.nojekyll` 与五个自包含静态页面，GitHub Pages 从 `main` 分支根目录（`/`）直接发布。推送前运行 `python3 scripts/refresh-design-atlas.py --check` 校验图源一致性即可。
