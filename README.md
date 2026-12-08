# GitHub Open Source Radar

一个完全运行在 GitHub 上的开源项目雷达。它使用 GitHub 官方仓库搜索 API 发现近期新晋或持续活跃的高关注项目，并通过相邻成功快照计算 Star 增量。

> 这里的“热门”是透明、可配置的代理指标，不等同于 GitHub Trending 的官方排名。脚本不会克隆或执行被扫描仓库的代码。

<!-- RADAR:START -->

## 最新雷达

- UTC：`2026-12-08T10:59:29Z`
- 北京时间：`2026-12-08T18:59:29+08:00`
- 数据源：GitHub REST Search repositories API
- 排除候选：27 个
- 说明：Star 增量按相邻两次成功快照计算。

### 新晋热门项目

查询规则：`created:>=2026-11-08 stars:>=100 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | 15,092 | +302 | Rust | MIT | 2026-12-08 | Rewrite your app in Rust, piece by piece, checked against the original at every step. Works with TypeScript, JavaScript… |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 13,350 | +1544 | Rust | GPL-3.0 | 2026-12-08 | A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server |
| [larpcity/larp](https://github.com/larpcity/larp) | 10,449 | +3446 | HLSL | GPL-3.0 | 2026-12-08 | larp (CNF Build) - GPL-3.0-or-later Xbox Series to Windows D3D12 compatibility layer source (commit 1c2a608). No game f… |
| [huami1314/GestaltX](https://github.com/huami1314/GestaltX) | 9,435 | +36 | Swift | GPL-3.0 | 2026-12-03 | An MobileGestalt editor for iOS 27.x, featuring region-code tweaks, device presets, backups. |
| [nvdriver/nvdriver](https://github.com/nvdriver/nvdriver) | 7,658 | +243 | Rust | MIT | 2026-12-08 | - |
| [Hut-hzf/ung220z-tool](https://github.com/Hut-hzf/ung220z-tool) | 7,605 | +95 | Python | MIT | 2026-11-29 | ung220z-tool 是一个针对 UNG220Z，另含中兴/烽火/华为/九联多厂商适配、固件指纹识别与分家族排障建议的一键凭据提取工具，仅限在你自己的设备上用于找回忘记的管理密码、迁移宽带配置或安全自查。 |
| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 7,005 | +135 | Rust | Apache-2.0 | 2026-12-07 | Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your app, port the hot functions with your coding agent,… |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 7,001 | +2897 | Python | MIT | 2026-12-07 | An agent harness that leaves the decisions to the model: one bash tool, a ~200-word prompt, a context the model manages… |
| [pithings/unkernel](https://github.com/pithings/unkernel) | 6,861 | +185 | TypeScript | GPL-2.0 | 2026-12-08 | A real Linux kernel, compiled to WebAssembly. It boots to a shell in less than a second. |
| [krisgfx9/Wireless-Device-Battery-Monitor](https://github.com/krisgfx9/Wireless-Device-Battery-Monitor) | 6,661 | +186 | C++ | GPL-3.0 | 2026-12-07 | Show the battery level of wireless mice, headsets, keyboards and controllers on the Windows 10/11 taskbar. Lightweight… |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 6,656 | +183 | Assembly | MIT | 2026-12-06 | Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 i… |
| [Eynnzerr/TelemetryCleaner](https://github.com/Eynnzerr/TelemetryCleaner) | 6,252 | +157 | Kotlin | MIT | 2026-12-08 | 基于 Shizuku 免 Root 清除国产安卓 SystemHelper、RegService 等系统预装隐私数据收集模块 |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 6,177 | +248 | TypeScript | Apache-2.0 | 2026-12-08 | The Super Game Agent — ship your first $100K game with AI. Unity &amp; Unreal for 20+ coding agents (Claude Code, Codex, De… |
| [deepseek-ai/chat-demo](https://github.com/deepseek-ai/chat-demo) | 5,699 | +18 | TypeScript | MIT | 2026-11-24 | Chat Demo |
| [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | 5,424 | +447 | JavaScript | MIT | 2026-12-07 | 100x is a skill by a former Cursor engineer that turns prompts into formally verified, production-ready code |
| [mxhm11cr/WSM](https://github.com/mxhm11cr/WSM) | 5,422 | +752 | C++ | Apache-2.0 | 2026-12-06 | Run macOS applications on your Windows desktop, with a background runtime and integrated app windows. |
| [WhiteBr1ck/agy-powertools](https://github.com/WhiteBr1ck/agy-powertools) | 5,402 | +336 | JavaScript | MIT | 2026-12-08 | Antigravity 2.0 原生界面增强插件：界面汉化、类 Codex 紧凑排版与阶段汇报、上下文与缓存监控、会话分支及本地用量面板 |
| [ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar) | 5,159 | +183 | TypeScript | MIT | 2026-12-08 | 白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送 |
| [Reukix/Reloc](https://github.com/Reukix/Reloc) | 5,107 | +90 | Swift | AGPL-3.0 | 2026-11-30 | iOS accessory-level location simulator(iAP2 / MFi-v3 / NMEA) |
| [XinaTian/MROffice](https://github.com/XinaTian/MROffice) | 5,105 | +12 | TypeScript | AGPL-3.0 | 2026-12-07 | MR Office is now part of MRNote → github.com/mrnote-ai/MRNote. The open-source editors closest to Microsoft Office (doc… |

### 近期活跃项目

查询规则：`pushed:>=2026-12-01 stars:>=1000 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 503,633 | +237 | Python | MIT | 2026-12-05 | A collective list of free APIs |
| [morluto/rea](https://github.com/morluto/rea) | 493,074 | +1265 | TypeScript | MIT | 2026-12-08 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:… |
| [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) | 460,053 | +48 | TypeScript | BSD-3-Clause | 2026-12-08 | freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free. |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) | 403,455 | +76 | Python | CC-BY-4.0 | 2026-12-07 | :books: Freely available programming books |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 395,844 | +90 | TypeScript | MIT | 2026-12-08 | The AI that really does things. Any OS. Any Platform. The lobster way. 🦞 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 342,459 | +930 | Shell | MIT | 2026-12-08 | Skills for Real Engineers. Straight from my .agents directory. |
| [obra/superpowers](https://github.com/obra/superpowers) | 334,724 | 基线 | Shell | MIT | 2026-12-08 | An agentic skills framework &amp; software development methodology that works. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 318,933 | +1047 | JavaScript | MIT | 2026-12-07 | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development… |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 292,191 | +459 | TypeScript | MIT | 2026-12-05 | DeepSeek Harness: Everything is a Plugin. |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | 291,189 | +52 | Python | MIT | 2026-12-07 | Curated list of project-based tutorials |
| [react/react](https://github.com/react/react) | 252,518 | -3 | JavaScript | MIT | 2026-12-08 | The library for web and native user interfaces. |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 231,755 | +261 | TypeScript | MIT | 2026-12-08 | The open source coding agent. |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) | 226,703 | 基线 | Python | MIT | 2026-12-08 | All Algorithms implemented in Python |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 218,182 | +449 | TypeScript | AGPL-3.0 | 2026-12-08 | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexa… |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 213,830 | +326 | Python | Unlicense | 2026-12-08 | A feature-rich command-line audio/video downloader |
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 201,446 | -27 | C++ | Apache-2.0 | 2026-12-08 | An Open Source Machine Learning Framework for Everyone |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | 200,344 | +178 | Python | MIT | 2026-12-03 | Python tool for converting files and office documents to Markdown. |
| [avelino/awesome-go](https://github.com/avelino/awesome-go) | 198,381 | +401 | Go | MIT | 2026-12-06 | A curated list of awesome Go frameworks, libraries and software |
| [microsoft/vscode](https://github.com/microsoft/vscode) | 195,785 | +15 | TypeScript | MIT | 2026-12-08 | Visual Studio Code |
| [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 194,638 | +9 | Rust | MIT | 2026-12-07 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyCodex — developed and maintained with no human int… |

---

“热门”由仓库搜索条件与 Star 增量共同定义，不代表 GitHub 官方 Trending 排名。

<!-- RADAR:END -->

## 默认规则

- 新晋热门：近 30 天创建且至少 100 Stars。
- 近期活跃：近 7 天有推送且至少 1,000 Stars。
- 排除 Fork、归档、禁用和无明确开源许可证的仓库。
- 每类读取最多 100 个候选，在首页展示前 20 个。
- 首次运行建立基线；后续运行按仓库数字 ID 计算 Star 增量，仓库改名不会丢失历史。

规则可在 [`config.json`](config.json) 中调整。

## 运行方式

只依赖 Python 3.11+ 标准库：

```bash
python src/radar.py --config config.json --data-dir data --readme README.md
```

可选环境变量 `GITHUB_TOKEN` 用于提高 API 限额。本仓库的定时任务使用 GitHub 自动生成、仅限本仓库的 Token，不需要个人访问令牌。

## 自动化

- 每天北京时间 08:17 自动扫描。
- 支持从 Actions 页面手动运行。
- 测试通过且报告发生变化后，由 `github-actions[bot]` 更新 `README.md` 和 `data/`。
- API 或数据校验失败时任务失败，不覆盖上一份成功报告。

## 测试

```bash
python -m unittest discover -s tests -v
```

## 数据

- `data/latest.json`：最近一次成功快照。
- `data/history/YYYY-MM-DD.json`：按 UTC 日期保存的历史快照；同日重复运行覆盖当日文件。

## 许可证

[MIT](LICENSE)

