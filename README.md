# GitHub 开源项目雷达

一个完全运行在 GitHub 上的开源项目雷达。它使用 GitHub 官方仓库搜索 API 发现近期新晋或持续活跃的高关注项目，并通过相邻成功快照计算 Star 增量。

> 这里的“热门”是透明、可配置的代理指标，不等同于 GitHub Trending 的官方排名。脚本不会克隆或执行被扫描仓库的代码。

<!-- RADAR:START -->

## 最新雷达

- UTC：`2026-12-23T06:12:22Z`
- 北京时间：`2026-12-23T14:12:22+08:00`
- 数据源：GitHub REST Search repositories API
- 排除候选：42 个
- 说明：Star 增量按相邻两次成功快照计算。

### 新晋热门项目

查询规则：`created:>=2026-11-23 stars:>=100 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 40,581 | +1592 | Python | MIT | 2026-12-23 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for macOS that works with any m… |
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 36,310 | +836 | Rust | GPL-3.0 | 2026-12-23 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CL… |
| [anthropics/rattle](https://github.com/anthropics/rattle) | 31,750 | +1432 | Rust | Apache-2.0 | 2026-12-17 | - |
| [tiann/iDroid](https://github.com/tiann/iDroid) | 19,249 | +845 | C++ | GPL-3.0 | 2026-12-23 | Run unmodified iOS natively on Android, in an ordinary app. Also iPadOS, macOS, watchOS and tvOS. No root, no emulation. |
| [rokartur/rscode](https://github.com/rokartur/rscode) | 15,065 | +454 | Rust | Apache-2.0 | 2026-12-22 | Visual Studio Code, rebuilt in Rust |
| [LewisOrton/tailremote](https://github.com/LewisOrton/tailremote) | 13,685 | +555 | C | AGPL-3.0 | 2026-12-21 | The fastest remote desktop. 0.5 MB native host (macOS · Windows · Linux), ultra-low-latency, butter smooth, over Tailsc… |
| [gary23w/f-ck\_data\_brokers](https://github.com/gary23w/f-ck_data_brokers) | 11,420 | +163 | Python | MIT | 2026-12-22 | f\*ck\_data\_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on y… |
| [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem) | 10,695 | +811 | C | AGPL-3.0 | 2026-12-22 | LTE on a $5 ESP32-S3: no modem chip, no SIM card. The Wi-Fi radio becomes a software-defined LTE phone with a SoftSIM,… |
| [nvdriver/nvdriver](https://github.com/nvdriver/nvdriver) | 10,020 | +126 | Rust | MIT | 2026-12-23 | Clean-room Rust Linux kernel driver for NVIDIA GPUs (Maxwell through Blackwell) with stock 580/620 CUDA, NVML, Vulkan,… |
| [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | 9,101 | +228 | JavaScript | MIT | 2026-12-22 | 100x is a skill by a former Cursor engineer that turns prompts into formally verified, production-ready code |
| [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 9,077 | +150 | JavaScript | MIT | 2026-12-22 | Game-Anything: Play Games. Learn Anything |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 8,433 | +72 | Python | MIT | 2026-12-21 | Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs… |
| [mxhm11cr/WSM](https://github.com/mxhm11cr/WSM) | 8,294 | +115 | C++ | Apache-2.0 | 2026-12-20 | Run Mac apps on Windows in separate windows or use the full desktop in Mac mode. Generally stable with macOS Tahoe; mac… |
| [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | 7,834 | +303 | Python | Apache-2.0 | 2026-12-23 | ACE Music V1 Flash: text to whole songs on your own computer, streamed faster than they play. A looped 2B language mode… |
| [saadkamal/opensky](https://github.com/saadkamal/opensky) | 7,545 | +380 | JavaScript | MIT | 2026-12-23 | The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text… |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 7,496 | +70 | TypeScript | Apache-2.0 | 2026-12-23 | The Super Game Agent — ship your first $100K game with AI. Unity &amp; Unreal for 20+ coding agents (Claude Code, Codex, De… |
| [azakhary/humanoit](https://github.com/azakhary/humanoit) | 6,926 | +523 | JavaScript | MIT | 2026-12-22 | Open-source 3D character editor for body and face sculpting, strand-based hair grooming, garment design and animation. |
| [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) | 6,002 | +55 | Python | MIT | 2026-12-16 | Unlimited SVG Works: Trace On — Projection of Visual Worlds into SVG-Anything |
| [Reukix/Reloc](https://github.com/Reukix/Reloc) | 5,721 | +22 | Swift | AGPL-3.0 | 2026-12-22 | iOS accessory-level location simulator(iAP2 / MFi-v3 / NMEA) |
| [sai2fast/zword](https://github.com/sai2fast/zword) | 5,555 | +664 | Rust | Apache-2.0 | 2026-12-22 | The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the… |

### 近期活跃项目

查询规则：`pushed:>=2026-12-16 stars:>=1000 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [morluto/rea](https://github.com/morluto/rea) | 508,146 | +1099 | TypeScript | MIT | 2026-12-23 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:… |
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 505,984 | +117 | Python | MIT | 2026-12-21 | A collective list of free APIs |
| [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) | 460,508 | +35 | TypeScript | BSD-3-Clause | 2026-12-22 | freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free. |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) | 404,209 | +74 | Python | CC-BY-4.0 | 2026-12-21 | :books: Freely available programming books |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,641 | +50 | TypeScript | MIT | 2026-12-23 | The AI that really does things. Any OS. Any Platform. The lobster way. 🦞 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 355,639 | +762 | Shell | MIT | 2026-12-21 | Skills for Real Engineers. Straight from my .agents directory. |
| [obra/superpowers](https://github.com/obra/superpowers) | 342,496 | +519 | Shell | MIT | 2026-12-18 | An agentic skills framework &amp; software development methodology that works. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 327,022 | +583 | JavaScript | MIT | 2026-12-22 | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development… |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 298,944 | +443 | TypeScript | MIT | 2026-12-17 | DeepSeek Harness: Everything is a Plugin. |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | 292,105 | +115 | Python | MIT | 2026-12-21 | Curated list of project-based tutorials |
| [react/react](https://github.com/react/react) | 251,602 | +50 | JavaScript | MIT | 2026-12-22 | The library for web and native user interfaces. |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 235,429 | +272 | Rust | MIT | 2026-12-23 | The open source coding agent. |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) | 226,941 | +21 | Python | MIT | 2026-12-22 | All Algorithms implemented in Python |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 223,203 | +368 | TypeScript | AGPL-3.0 | 2026-12-22 | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexa… |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 217,636 | +234 | Python | Unlicense | 2026-12-22 | A feature-rich command-line audio/video downloader |
| [stablyai/orca](https://github.com/stablyai/orca) | 205,790 | +2728 | TypeScript | MIT | 2026-12-23 | Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex). Available on desktop… |
| [avelino/awesome-go](https://github.com/avelino/awesome-go) | 201,247 | +191 | Go | MIT | 2026-12-22 | A curated list of awesome Go frameworks, libraries and software |
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 200,325 | +30 | C++ | Apache-2.0 | 2026-12-23 | An Open Source Machine Learning Framework for Everyone |
| [microsoft/vscode](https://github.com/microsoft/vscode) | 194,681 | +55 | TypeScript | MIT | 2026-12-23 | Visual Studio Code |
| [ultraworkers/claw-code](https://github.com/ultraworkers/claw-code) | 194,163 | -35 | Rust | MIT | 2026-12-23 | An agent-managed museum exhibit, built in Rust with Gajae-Code / LazyCodex — developed and maintained with no human int… |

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

