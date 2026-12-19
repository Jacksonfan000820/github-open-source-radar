# GitHub 开源项目雷达

一个完全运行在 GitHub 上的开源项目雷达。它使用 GitHub 官方仓库搜索 API 发现近期新晋或持续活跃的高关注项目，并通过相邻成功快照计算 Star 增量。

> 这里的“热门”是透明、可配置的代理指标，不等同于 GitHub Trending 的官方排名。脚本不会克隆或执行被扫描仓库的代码。

<!-- RADAR:START -->

## 最新雷达

- UTC：`2026-12-19T05:24:46Z`
- 北京时间：`2026-12-19T13:24:46+08:00`
- 数据源：GitHub REST Search repositories API
- 排除候选：32 个
- 说明：Star 增量按相邻两次成功快照计算。

### 新晋热门项目

查询规则：`created:>=2026-11-19 stars:>=100 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 32,465 | +931 | Rust | GPL-3.0 | 2026-12-14 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CL… |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 31,261 | +4295 | Python | MIT | 2026-12-18 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for macOS that works with any m… |
| [tiann/iDroid](https://github.com/tiann/iDroid) | 16,414 | +710 | C++ | GPL-3.0 | 2026-12-19 | Open an app. You're in iOS. |
| [skuza-oss/vodka](https://github.com/skuza-oss/vodka) | 14,180 | +745 | HLSL | GPL-3.0 | 2026-12-19 | VODKA — high-performance Windows D3D12 Xbox Series compatibility layer and desktop launcher by skuza. Community: https:… |
| [rokartur/rscode](https://github.com/rokartur/rscode) | 13,521 | +598 | Rust | Apache-2.0 | 2026-12-18 | Visual Studio Code, rebuilt in Rust |
| [anthropics/rattle](https://github.com/anthropics/rattle) | 11,550 | 基线 | Rust | Apache-2.0 | 2026-12-17 | - |
| [LewisOrton/tailremote](https://github.com/LewisOrton/tailremote) | 11,243 | +774 | C | AGPL-3.0 | 2026-12-19 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Omarchy), ultra-low-latency, butter smooth, over Tail… |
| [gary23w/f-ck\_data\_brokers](https://github.com/gary23w/f-ck_data_brokers) | 10,704 | +191 | Python | MIT | 2026-12-18 | f\*ck\_data\_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on y… |
| [nvdriver/nvdriver](https://github.com/nvdriver/nvdriver) | 9,487 | +127 | Rust | MIT | 2026-12-19 | Clean-room Rust Linux kernel driver for NVIDIA GPUs (Maxwell through Blackwell) with stock 580/620 CUDA, NVML, Vulkan,… |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 8,931 | +61 | Assembly | MIT | 2026-12-19 | Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 i… |
| [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 8,410 | +155 | JavaScript | MIT | 2026-12-18 | Game-Anything: Play Games. Learn Anything |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 7,988 | +426 | Python | MIT | 2026-12-18 | Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs… |
| [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | 7,909 | +208 | JavaScript | MIT | 2026-12-18 | 100x is a skill by a former Cursor engineer that turns prompts into formally verified, production-ready code |
| [mxhm11cr/WSM](https://github.com/mxhm11cr/WSM) | 7,906 | +147 | C++ | Apache-2.0 | 2026-12-14 | Run Mac apps on Windows in their own windows, with Xcode, iOS Simulator and desktop integration. macOS 27 support is ex… |
| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 7,901 | +97 | Rust | Apache-2.0 | 2026-12-19 | Find what's slow, test a fix in a private copy and prove the time saved, with the diff and the memory cost. CLI, MCP se… |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 7,215 | +61 | TypeScript | Apache-2.0 | 2026-12-19 | The Super Game Agent — ship your first $100K game with AI. Unity &amp; Unreal for 20+ coding agents (Claude Code, Codex, De… |
| [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast) | 5,961 | +57 | TypeScript | MIT | 2026-12-18 | Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Desktop/IDE): cuts LLM turns (-34%), token quota (-31%)… |
| [saadkamal/opensky](https://github.com/saadkamal/opensky) | 5,788 | +769 | JavaScript | MIT | 2026-12-18 | The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text… |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 5,728 | +91 | Python | MIT | 2026-12-16 | Unlimited SVG Works: Trace On — Projection of Visual Worlds into SVG-Anything |
| [Reukix/Reloc](https://github.com/Reukix/Reloc) | 5,614 | +26 | Swift | AGPL-3.0 | 2026-11-30 | iOS accessory-level location simulator(iAP2 / MFi-v3 / NMEA) |

### 近期活跃项目

查询规则：`pushed:>=2026-12-12 stars:>=1000 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 505,426 | +90 | Python | MIT | 2026-12-17 | A collective list of free APIs |
| [morluto/rea](https://github.com/morluto/rea) | 504,114 | +969 | TypeScript | MIT | 2026-12-19 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:… |
| [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) | 460,358 | +4 | TypeScript | BSD-3-Clause | 2026-12-19 | freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free. |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) | 403,967 | +7 | Python | CC-BY-4.0 | 2026-12-17 | :books: Freely available programming books |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,424 | +44 | TypeScript | MIT | 2026-12-19 | The AI that really does things. Any OS. Any Platform. The lobster way. 🦞 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 352,229 | +1109 | Shell | MIT | 2026-12-18 | Skills for Real Engineers. Straight from my .agents directory. |
| [obra/superpowers](https://github.com/obra/superpowers) | 340,524 | +599 | Shell | MIT | 2026-12-18 | An agentic skills framework &amp; software development methodology that works. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 324,770 | +331 | JavaScript | MIT | 2026-12-18 | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development… |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 297,309 | +457 | TypeScript | MIT | 2026-12-17 | DeepSeek Harness: Everything is a Plugin. |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | 291,818 | +28 | Python | MIT | 2026-12-14 | Curated list of project-based tutorials |
| [react/react](https://github.com/react/react) | 251,501 | +15 | JavaScript | MIT | 2026-12-18 | The library for web and native user interfaces. |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 234,292 | +311 | Rust | MIT | 2026-12-19 | The open source coding agent. |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 221,766 | +283 | TypeScript | AGPL-3.0 | 2026-12-18 | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexa… |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 216,575 | +228 | Python | Unlicense | 2026-12-18 | A feature-rich command-line audio/video downloader |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 216,145 | +589 | JavaScript | MIT | 2026-12-14 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | 202,669 | +147 | Python | MIT | 2026-12-14 | Python tool for converting files and office documents to Markdown. |
| [avelino/awesome-go](https://github.com/avelino/awesome-go) | 200,361 | +188 | Go | MIT | 2026-12-18 | A curated list of awesome Go frameworks, libraries and software |
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 200,248 | +23 | C++ | Apache-2.0 | 2026-12-19 | An Open Source Machine Learning Framework for Everyone |
| [stablyai/orca](https://github.com/stablyai/orca) | 194,893 | +2293 | TypeScript | MIT | 2026-12-19 | Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop… |
| [microsoft/vscode](https://github.com/microsoft/vscode) | 194,538 | +40 | TypeScript | MIT | 2026-12-19 | Visual Studio Code |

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

## 每周 AI 视频周报

日更雷达解决「今天有什么新的」，周报解决「这一周谁在真正涨」。后者不能靠日榜排名，必须拿同一批仓库在两周之间的星数相减。

```bash
python src/weekly_ai_video.py --data-dir data --out docs/weekly
```

口径写在脚本里，不外挂配置：

- 三条查询：`topic:text-to-video`、`topic:ai-video`、`description` 含 `video generation`；星数下限 30，排除 fork 与归档。
- 排除下载器（yt-dlp）、素材与相册管理（immich）、纯字幕转写——它们描述里也带 video，但跟「生成视频」不是一回事。
- 净增 = 本周星数 − 上周自己快照的星数。**净增为 0 的项目不进榜**，一周没动对读者没有信息量。
- 首次运行只建基线，第二周才有净增。这是设计，不是失败。

产出：`docs/weekly/YYYY-Www.md`（可直接贴 X 或发 Issue）+ `data/weekly/YYYY-Www.json`（下周的基线）。

定时任务模板在 `docs/workflows/weekly-ai-video.yml`。当前 GitHub 令牌没有 `workflow` 权限，暂时没放进 `.github/workflows/`；要启用自动化，把它拷过去再推一次即可。

「值得深挖」的判据是三条同时满足：本周净增为正、最近 14 天有推送、描述不少于 30 字。只涨不维护的项目多半是被转发带起来的，点进去常常没有可用的东西。

## 自动化

- 每天北京时间 08:17 自动扫描。
- 每周一北京时间 09:23 生成 AI 视频周报。
- 支持从 Actions 页面手动运行。
- 测试通过且报告发生变化后，由 `github-actions[bot]` 更新 `README.md`、`docs/weekly/` 和 `data/`。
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

