# GitHub 开源项目雷达

一个完全运行在 GitHub 上的开源项目雷达。它使用 GitHub 官方仓库搜索 API 发现近期新晋或持续活跃的高关注项目，并通过相邻成功快照计算 Star 增量。

> 这里的“热门”是透明、可配置的代理指标，不等同于 GitHub Trending 的官方排名。脚本不会克隆或执行被扫描仓库的代码。

<!-- RADAR:START -->

## 最新雷达

- UTC：`2026-12-12T14:53:37Z`
- 北京时间：`2026-12-12T22:53:37+08:00`
- 数据源：GitHub REST Search repositories API
- 排除候选：27 个
- 说明：Star 增量按相邻两次成功快照计算。

### 新晋热门项目

查询规则：`created:>=2026-11-12 stars:>=100 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | 18,940 | +777 | Rust | GPL-3.0 | 2026-12-12 | A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CL… |
| [larpcity/larp](https://github.com/larpcity/larp) | 16,350 | +407 | HLSL | GPL-3.0 | 2026-12-12 | LarpCity main repository. Read-only mirror: git.larpcity.xyz/larpcity/larp |
| [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | 16,290 | +209 | Rust | MIT | 2026-12-12 | Rewrite your app in Rust, piece by piece, checked against the original at every step. Works with TypeScript, JavaScript… |
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 10,786 | +501 | Python | MIT | 2026-12-12 | The bitter lesson, applied to agent harnesses: preset workflows help weaker models but hold frontier ones back. Freehan… |
| [tiann/iDroid](https://github.com/tiann/iDroid) | 9,501 | +2304 | C++ | GPL-3.0 | 2026-12-12 | Open an app. You're in iOS. |
| [nvdriver/nvdriver](https://github.com/nvdriver/nvdriver) | 8,189 | +187 | Rust | MIT | 2026-12-12 | - |
| [Hut-hzf/ung220z-tool](https://github.com/Hut-hzf/ung220z-tool) | 8,150 | +191 | Python | MIT | 2026-11-29 | ung220z-tool 是一个针对 UNG220Z，另含中兴/烽火/华为/九联多厂商适配、固件指纹识别与分家族排障建议的一键凭据提取工具，仅限在你自己的设备上用于找回忘记的管理密码、迁移宽带配置或安全自查。 |
| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 7,328 | +64 | Rust | Apache-2.0 | 2026-12-12 | Don't rewrite it in Rust. Rewrite the 5% that's slow: profile your app, port the hot functions with your coding agent,… |
| [pithings/unkernel](https://github.com/pithings/unkernel) | 7,300 | +70 | TypeScript | GPL-2.0 | 2026-12-11 | A real Linux kernel, compiled to WebAssembly. It boots to a shell in less than a second. |
| [krisgfx9/Wireless-Device-Battery-Monitor](https://github.com/krisgfx9/Wireless-Device-Battery-Monitor) | 7,196 | +115 | C++ | GPL-3.0 | 2026-12-11 | Show the battery level of wireless mice, headsets, keyboards and controllers on the Windows 10/11 taskbar. Lightweight… |
| [mxhm11cr/WSM](https://github.com/mxhm11cr/WSM) | 7,177 | +117 | C++ | Apache-2.0 | 2026-12-11 | Run macOS apps on Windows in their own windows. WSM manages the runtime, with Xcode, iOS Simulator, USB device forwardi… |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 7,096 | +53 | Assembly | MIT | 2026-12-12 | Beyond Linux, CUDA, and the OS: bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 i… |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 6,759 | +71 | TypeScript | Apache-2.0 | 2026-12-12 | The Super Game Agent — ship your first $100K game with AI. Unity &amp; Unreal for 20+ coding agents (Claude Code, Codex, De… |
| [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | 6,412 | +278 | JavaScript | MIT | 2026-12-11 | Game-Anything: Play Games. Learn Anything |
| [DeadInternetStudios/100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill) | 6,348 | +204 | JavaScript | MIT | 2026-12-12 | 100x is a skill by a former Cursor engineer that turns prompts into formally verified, production-ready code |
| [WhiteBr1ck/agy-powertools](https://github.com/WhiteBr1ck/agy-powertools) | 6,240 | +173 | JavaScript | MIT | 2026-12-12 | Antigravity 2.0 原生界面增强插件：界面汉化、类 Codex 紧凑排版与阶段汇报、上下文与缓存监控、会话分支及本地用量面板 |
| [deepseek-ai/chat-demo](https://github.com/deepseek-ai/chat-demo) | 5,751 | +4 | TypeScript | MIT | 2026-11-24 | Chat Demo |
| [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) | 5,524 | +1710 | Python | MIT | 2026-12-10 | Your own uncensored AI on your computer or phone. One command checks your device, picks the best ranked model, installs… |
| [ZiChuanLan/freebie-radar](https://github.com/ZiChuanLan/freebie-radar) | 5,520 | +43 | TypeScript | MIT | 2026-12-12 | 白嫖与资讯资源聚合雷达：100+个源定时采集 + AI 二审过滤假福利 + 获取方式分级隔离抽奖/试用/推广 + Telegram 即时推送 |
| [RMvdesi/obsidian-prism](https://github.com/RMvdesi/obsidian-prism) | 5,497 | +72 | JavaScript | GPL-3.0 | 2026-12-12 | Optical UI, damped-spring choreography, 512K shallow-water vial, pixel mascots &amp; dual-mode thought suite for Antigravit… |

### 近期活跃项目

查询规则：`pushed:>=2026-12-05 stars:>=1000 fork:false archived:false`

| 项目 | Stars | 增量 | 语言 | 许可证 | 最近推送 | 简介 |
|---|---:|---:|---|---|---|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 504,461 | +165 | Python | MIT | 2026-12-11 | A collective list of free APIs |
| [morluto/rea](https://github.com/morluto/rea) | 497,150 | +761 | TypeScript | MIT | 2026-12-12 | Reverse engineer anything, Reimagine everything. RE anything from app behavior down to native binaries.   Discord:… |
| [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) | 460,193 | +6 | TypeScript | BSD-3-Clause | 2026-12-12 | freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free. |
| [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) | 403,681 | +51 | Python | CC-BY-4.0 | 2026-12-10 | :books: Freely available programming books |
| [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,041 | +31 | TypeScript | MIT | 2026-12-12 | The AI that really does things. Any OS. Any Platform. The lobster way. 🦞 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 345,430 | +572 | Shell | MIT | 2026-12-12 | Skills for Real Engineers. Straight from my .agents directory. |
| [obra/superpowers](https://github.com/obra/superpowers) | 336,720 | +423 | Shell | MIT | 2026-12-12 | An agentic skills framework &amp; software development methodology that works. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 321,618 | +435 | JavaScript | MIT | 2026-12-10 | The agent harness performance optimization system. Skills, instincts, memory, security, and research-first development… |
| [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | 293,848 | +375 | TypeScript | MIT | 2026-12-12 | DeepSeek Harness: Everything is a Plugin. |
| [practical-tutorials/project-based-learning](https://github.com/practical-tutorials/project-based-learning) | 291,423 | +52 | Python | MIT | 2026-12-07 | Curated list of project-based tutorials |
| [react/react](https://github.com/react/react) | 252,548 | +18 | JavaScript | MIT | 2026-12-12 | The library for web and native user interfaces. |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 232,597 | +142 | TypeScript | MIT | 2026-12-12 | The open source coding agent. |
| [TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) | 226,771 | +13 | Python | MIT | 2026-12-08 | All Algorithms implemented in Python |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 219,657 | +327 | TypeScript | AGPL-3.0 | 2026-12-12 | Firecrawl is the knowledge infrastructure to make your agents smarter. It connects your agents to the web, and to Alexa… |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | 214,890 | +231 | Python | Unlicense | 2026-12-12 | A feature-rich command-line audio/video downloader |
| [ossu/computer-science](https://github.com/ossu/computer-science) | 212,961 | +458 | HTML | MIT | 2026-12-09 | 🎓 Path to a free self-taught education in Computer Science! |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 210,111 | +1099 | JavaScript | MIT | 2026-12-12 | Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. |
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow) | 201,294 | -101 | C++ | Apache-2.0 | 2026-12-12 | An Open Source Machine Learning Framework for Everyone |
| [avelino/awesome-go](https://github.com/avelino/awesome-go) | 199,146 | +189 | Go | MIT | 2026-12-12 | A curated list of awesome Go frameworks, libraries and software |
| [microsoft/vscode](https://github.com/microsoft/vscode) | 195,518 | -94 | TypeScript | MIT | 2026-12-12 | Visual Studio Code |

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

