#!/usr/bin/env python3
"""每周 AI 视频仓库周报：自己搜、自己存基线，按周算 Star 净增。

为什么不复用日更雷达的历史快照：
日更雷达的查询是「全站新晋 / 全站活跃」，每期只留一两百个仓库，其中跟
视频有关的常常不到十个，拿它算周报等于零。周报必须用自己的一套横向
查询（topic:text-to-video 等），然后跟「上一周自己的快照」相减。

所以这里自带基线：每周结果写进 data/weekly/YYYY-Www.json，下一周读它。
第一次跑只有基线，第二周才有净增——这是设计，不是 bug。

用法：
    python3 src/weekly_ai_video.py --data-dir data --out docs/weekly
    python3 src/weekly_ai_video.py --data-dir data --out docs/weekly --top 3
    python3 src/weekly_ai_video.py --data-dir data --out docs/weekly --no-net   # 只读本地
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

API = "https://api.github.com/search/repositories"
UA = {"User-Agent": "weekly-ai-video-radar/1.0", "Accept": "application/vnd.github+json"}

# 三条查询覆盖三种「跟视频有关」的仓库，靠 topic 比靠关键词描述准得多。
QUERIES = (
    ("text_to_video", "文生视频", "topic:text-to-video"),
    ("ai_video", "AI 视频工具", "topic:ai-video"),
    ("video_generation", "视频生成", '"video generation" in:description'),
)

EXCLUDE = (
    "downloader", "video download", "media management", "photo and video management",
    "字幕", "transcri",
)


def is_relevant(repo: dict[str, Any]) -> bool:
    text = f"{repo.get('description') or ''} {repo.get('name_with_owner') or ''}".lower()
    if any(word in text for word in EXCLUDE):
        return False
    if repo.get("archived") or repo.get("fork"):
        return False
    return (repo.get("stars") or 0) >= 30


def search(query: str, *, stars: int = 30, limit: int = 50, timeout: float = 25.0) -> list[dict]:
    full = f"{query} stars:>={stars} archived:false fork:false"
    url = f"{API}?q={urllib.parse.quote(full)}&sort=stars&order=desc&per_page={limit}"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA),
                                        timeout=timeout) as resp:
                payload = json.loads(resp.read().decode("utf-8", "ignore"))
            break
        except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
            if attempt == 2:
                raise RuntimeError(f"搜索失败：{query}（{exc}）") from exc
            continue
    rows = []
    for item in payload.get("items") or []:
        repo = {
            "repo": item["full_name"],
            "url": item["html_url"],
            "stars": item["stargazers_count"],
            "language": item.get("language"),
            "description": item.get("description") or "",
            "pushed_at": (item.get("pushed_at") or "")[:10],
            "created_at": (item.get("created_at") or "")[:10],
            "archived": bool(item.get("archived")),
            "fork": bool(item.get("is_fork") or item.get("fork")),
            "topics": item.get("topics") or [],
        }
        if is_relevant(repo):
            rows.append(repo)
    return rows


def sweep(limit: int) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    failures = 0
    for key, _, query in QUERIES:
        try:
            out[key] = search(query, limit=limit)
        except RuntimeError as exc:
            print(f"[{key} 失败] {exc}", file=sys.stderr)
            out[key] = []
            failures += 1
    if failures == len(QUERIES):
        raise RuntimeError("三条查询全部失败，检查网络或 API 限额")
    return out


def previous_week(data_dir: Path, now: datetime) -> tuple[str, dict[str, int]] | None:
    """找上一次的周快照，取 repo → stars 映射做基线。"""
    folder = data_dir / "weekly"
    if not folder.is_dir():
        return None
    files = sorted(folder.glob("*.json"))
    if not files:
        return None
    candidates = [p for p in files if p.stem < f"{now.isocalendar()[0]}-W{now.isocalendar()[1]:02d}"]
    if not candidates:
        return None
    path = candidates[-1]
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    baseline: dict[str, int] = {}
    for group in (payload.get("groups") or {}).values():
        for repo in group:
            baseline[repo["repo"]] = repo["stars"]
    return path.stem, baseline


def rank(groups: dict[str, list[dict]], baseline: dict[str, int]) -> tuple[list, list]:
    """合并三组、按仓库去重，算出净增。基线里没有的算新出现。"""
    merged: dict[str, dict] = {}
    for key, rows in groups.items():
        for row in rows:
            item = merged.setdefault(row["repo"], {**row, "tags": []})
            item["tags"].append(key)
            item["stars"] = max(item["stars"], row["stars"])
    tracked, fresh = [], []
    for repo, row in merged.items():
        if repo in baseline:
            row["delta"] = row["stars"] - baseline[repo]
            tracked.append(row)
        else:
            row["delta"] = None
            fresh.append(row)
    tracked.sort(key=lambda r: (-(r["delta"] or 0), -r["stars"]))
    fresh.sort(key=lambda r: -r["stars"])
    # 净增为 0 的不进榜：一周没动的项目对读者没有信息量，列出来只是凑数。
    tracked = [row for row in tracked if (row["delta"] or 0) > 0]
    return tracked, fresh


def pick_deep_dive(tracked: list[dict], n: int = 3) -> list[dict]:
    """值得深挖 = 涨了 + 还在推 + 描述讲得清用途。

    只涨不维护的项目多半是被转发带起来的，点进去常常没东西可用。
    """
    cutoff = (datetime.now(timezone.utc) - timedelta(days=14)).date().isoformat()
    pool = [
        row for row in tracked
        if (row["delta"] or 0) > 0
        and row["pushed_at"] >= cutoff
        and len(row["description"]) >= 30
    ]
    return pool[:n]


def render(tracked: list[dict], fresh: list[dict], deep: list[dict],
           baseline: str | None, now: datetime) -> str:
    iso = now.isocalendar()
    lines = [
        f"# AI 视频仓库周报 · {iso[0]}-W{iso[1]:02d}",
        "",
        f"对比基线：{baseline or '无（本周为首期基线）'}　数据源：GitHub Search API",
        "",
    ]
    if baseline is None:
        lines += ["> 首期只建基线，下周才有净增。往后的净增都是跟上周自己的快照相减，"
                  "不是跟日榜排名比。", ""]

    lines += ["## 本周涨得最快", ""]
    if tracked:
        lines += ["| 项目 | 本周净增 | 总 Stars | 语言 | 最近推送 | 简介 |", "|---|---:|---:|---|---|---|"]
        for row in tracked[:10]:
            lines.append(
                f"| [{row['repo']}]({row['url']}) | {row['delta']:+d} | {row['stars']:,} | "
                f"{row['language'] or '-'} | {row['pushed_at']} | {row['description'][:80]} |"
            )
    else:
        lines.append("本周还没有可比的基线，或没有项目上涨。")
    lines.append("")

    if deep:
        lines += ["## 值得深挖的三个", ""]
        for row in deep:
            lines += [f"**{row['repo']}**　本周 {row['delta']:+d} 星，总 {row['stars']:,}",
                      "", row["description"][:220], "",
                      f"看这里：{row['url']}　最近推送 {row['pushed_at']}", ""]

    if fresh:
        lines += ["## 本周新出现的高星项目", ""]
        for row in fresh[:6]:
            lines.append(f"- [{row['repo']}]({row['url']}) · {row['stars']:,} 星 · "
                         f"{row['description'][:70]}")
        lines.append("")

    lines += ["---", "",
              "口径：topic 为 text-to-video / ai-video 或描述含 video generation；"
              "排除下载器、素材管理、纯编辑与归档仓库；星数下限 30。"]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="AI 视频仓库周报")
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--no-net", action="store_true", help="不联网，只读已有周快照")
    args = parser.parse_args(argv)

    now = datetime.now(timezone.utc)
    iso = now.isocalendar()
    week_key = f"{iso[0]}-W{iso[1]:02d}"

    prev = previous_week(args.data_dir, now)
    baseline_name, baseline = (prev if prev else (None, {}))

    if args.no_net:
        groups = {}
        path = args.data_dir / "weekly" / f"{week_key}.json"
        if path.is_file():
            groups = json.loads(path.read_text(encoding="utf-8")).get("groups") or {}
        if not groups:
            print("本地没有本周快照，且指定了 --no-net", file=sys.stderr)
            return 2
    else:
        groups = sweep(args.limit)
        target = args.data_dir / "weekly" / f"{week_key}.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(
            {"week": week_key, "generated_at": now.isoformat(timespec="seconds"),
             "groups": groups}, ensure_ascii=False, indent=2), encoding="utf-8")

    tracked, fresh = rank(groups, baseline)
    text = render(tracked, fresh, pick_deep_dive(tracked, args.top), baseline_name, now)
    args.out.mkdir(parents=True, exist_ok=True)
    out_path = args.out / f"{week_key}.md"
    out_path.write_text(text, encoding="utf-8")
    print(f"周报已写入 {out_path}（跟踪 {len(tracked)} 个 / 新出现 {len(fresh)} 个）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())