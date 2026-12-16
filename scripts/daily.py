#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""daily.py — llm-price-archive daily snapshot + diff (pure stdlib, unattended)

Fetches the LiteLLM community-maintained model price JSON (keyless), snapshots
every priced model to data/YYYY-MM/DD.json, diffs against the previous
snapshot, and renders the day's new models / price drops / price increases
into the README Today section. Fallback source: OpenRouter public models API
(also keyless). Diff is only computed against a snapshot of the SAME source
(model id spaces differ between sources — apples to apples only).

失败降级链：两源各重试 3 次 → 全败则不提交退出 → 看门狗：近 3 天无快照自动开 issue。

用法：
  python3 scripts/daily.py                # snapshot + diff + 本地 commit（不 push）
  python3 scripts/daily.py --dry-run      # 拉取 + 打印渲染结果，不写不提交
  python3 scripts/daily.py --date 2026-12-14  # 指定日期（测试/补跑）
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Windows 控制台默认 GBK，输出含非 ASCII 会炸；runner 是 UTF-8 无影响（幂等）
if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

BEIJING = timezone(timedelta(hours=8))
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"
DATA_DIR = ROOT / "data"
LITELLM_URL = ("https://raw.githubusercontent.com/BerriAI/litellm/main/"
               "model_prices_and_context_window.json")
OPENROUTER_URL = "https://openrouter.ai/api/v1/models"
MARK_START = "<!-- price-diff:start -->"
MARK_END = "<!-- price-diff:end -->"
TOP_SHOW = 10   # README 每类展示上限（全量在快照文件里）


def http_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "llm-price-archive/1.0"})
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.load(resp)


def fetch_litellm():
    data = http_json(LITELLM_URL)
    snap = {}
    for mid, info in data.items():
        if not isinstance(info, dict):
            continue
        i, o = info.get("input_cost_per_token"), info.get("output_cost_per_token")
        if i is None and o is None:
            continue
        snap[mid] = {"i": float(i) if i is not None else None,
                     "o": float(o) if o is not None else None}
    return snap


def fetch_openrouter():
    data = http_json(OPENROUTER_URL)
    snap = {}
    for m in data.get("data", []):
        p = m.get("pricing") or {}
        i, o = p.get("prompt"), p.get("completion")
        if i is None and o is None:
            continue
        snap[m["id"]] = {"i": float(i) if i is not None else None,
                         "o": float(o) if o is not None else None}
    return snap


def fetch():
    """主源 LiteLLM（全厂商 5000+ 型号），备源 OpenRouter；每源各重试 3 次。"""
    for name, fn in (("litellm", fetch_litellm), ("openrouter", fetch_openrouter)):
        for attempt in range(1, 4):
            try:
                snap = fn()
                if snap:
                    print(f"[src] source={name}: {len(snap)} priced models")
                    return snap, name
            except Exception as err:
                print(f"[warn] {name} attempt {attempt} failed: {err}", file=sys.stderr)
                time.sleep(10 * attempt)
    return None, None


def snapshot_path(date_str):
    return DATA_DIR / date_str[:7] / f"{date_str}.json"


def prev_snapshot(date_str, source):
    """昨天（或更近的历史）同源快照；跨源不比（模型 id 空间不同）。"""
    for k in range(1, 8):
        d = (datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=k)).strftime("%Y-%m-%d")
        p = snapshot_path(d)
        if p.exists():
            old = json.loads(p.read_text(encoding="utf-8"))
            if old.get("source") == source:
                return old["models"]
            print(f"[note] {d} 快照来源不同（{old.get('source')}），跳过 diff 仅存快照")
            return None
    return None


def fmt_usd(per_token):
    if per_token is None:
        return "—"
    p = per_token * 1_000_000   # 展示口径：$/1M tokens
    s = f"{p:.4f}".rstrip("0").rstrip(".")
    return f"${s}"


def diff(old, new):
    added = sorted(set(new) - set(old))
    dropped = sorted(set(old) - set(new))
    drops, rises = [], []
    for mid in set(new) & set(old):
        chg = []
        for k in ("i", "o"):
            a, b = old[mid].get(k), new[mid].get(k)
            if a is not None and b is not None and a != b:
                chg.append((k, a, b))
        if not chg:
            continue
        rel = max((b - a) / a if a else 1.0 for k, a, b in chg)
        (rises if rel > 0 else drops).append((mid, chg, rel))
    drops.sort(key=lambda x: x[2])
    rises.sort(key=lambda x: -x[2])
    return added, dropped, drops, rises


def change_line(mid, chg):
    parts = []
    for k, a, b in chg:
        label = "in" if k == "i" else "out"
        parts.append(f"{label} {fmt_usd(a)}→{fmt_usd(b)}/1M")
    return f"- `{mid}` — " + " · ".join(parts)


def render(date_str, models, source, diff_result):
    added, dropped, drops, rises = diff_result or ([], [], [], [])
    lines = [f"**{date_str}** — {len(models)} priced models tracked (source: {source})"]
    if diff_result is None:
        lines.append("_No same-source snapshot to diff against (first run or source switched) — baseline saved._")
        return "\n".join(lines)
    lines.append(f"🆕 **New models: {len(added)}** · 📉 **Drops: {len(drops)}** · "
                 f"📈 **Increases: {len(rises)}** · 🚪 Removed: {len(dropped)}")
    if added:
        lines.append("\n**New models**" + (f" (top {TOP_SHOW} shown)" if len(added) > TOP_SHOW else ""))
        for mid in added[:TOP_SHOW]:
            lines.append(f"- `{mid}` — in {fmt_usd(models[mid]['i'])} · out {fmt_usd(models[mid]['o'])}/1M")
    if drops:
        lines.append("\n**Price drops**" + (f" (top {TOP_SHOW} by relative change)" if len(drops) > TOP_SHOW else ""))
        for mid, chg, rel in drops[:TOP_SHOW]:
            lines.append(change_line(mid, chg) + f" · −{abs(rel)*100:.1f}%")
    if rises:
        lines.append("\n**Price increases**" + (f" (top {TOP_SHOW} by relative change)" if len(rises) > TOP_SHOW else ""))
        for mid, chg, rel in rises[:TOP_SHOW]:
            lines.append(change_line(mid, chg) + f" · +{rel*100:.1f}%")
    return "\n".join(lines)


def splice(readme_text, digest):
    head = readme_text.split(MARK_START, 1)[0]
    tail = readme_text.split(MARK_END, 1)[1]
    return head + f"{MARK_START}\n{digest}\n{MARK_END}" + tail


def watchdog(date_str):
    days = [(datetime.strptime(date_str, "%Y-%m-%d") - timedelta(days=k)).strftime("%Y-%m-%d")
            for k in (1, 2, 3)]
    if any(snapshot_path(d).exists() for d in days):
        return
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    token = os.environ.get("GH_TOKEN", "")
    if not (repo and token):
        print("[watchdog] No snapshot for 3 days, but no GH_TOKEN — skip issue", file=sys.stderr)
        return
    subprocess.run(
        ["gh", "issue", "create", "--repo", repo,
         "--title", f"[watchdog] No snapshot for 3 consecutive days (as of {date_str})",
         "--body", "Automated watchdog: no snapshot file under data/ for the last 3 days. "
                   "Check the Actions run logs and source reachability "
                   "(raw.githubusercontent.com/BerriAI/litellm, openrouter.ai). "
                   "Auto-created by the failure path; close after triage."],
        check=False,
    )


def commit(date_str):
    changed = subprocess.run(["git", "status", "--porcelain"],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    if not changed:
        print("[skip] nothing to commit")
        return
    env = dict(os.environ)
    stamp = datetime.now(BEIJING).strftime("%Y-%m-%dT%H:%M:%S+08:00")
    env["GIT_AUTHOR_DATE"] = stamp
    env["GIT_COMMITTER_DATE"] = stamp
    subprocess.run(["git", "add", "README.md", "README.zh-CN.md", "data/"], cwd=ROOT, check=True)
    subprocess.run(["git", "commit", "-m", f"daily: price snapshot {date_str}"],
                   cwd=ROOT, check=True, env=env)
    print(f"[ok] committed: daily: price snapshot {date_str}（push 由 workflow/人工执行）")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default=datetime.now(BEIJING).strftime("%Y-%m-%d"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    models, source = fetch()
    if models is None:
        watchdog(args.date)
        sys.exit("[FATAL] both sources failed, giving up today (watchdog triaged)")

    if snapshot_path(args.date).exists() and not args.dry_run:
        print(f"[skip] {args.date} snapshot already exists（幂等保护）")
        return

    old = prev_snapshot(args.date, source)
    diff_result = diff(old, models) if old else None
    digest = render(args.date, models, source, diff_result)

    if args.dry_run:
        print(digest[:3000])
        print(f"\n[dry] {len(models)} models, source={source}, "
              f"diff={'yes' if diff_result else 'none (no same-source baseline)'}")
        return

    p = snapshot_path(args.date)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"source": source, "models": models},
                            ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    readme_text = README.read_text(encoding="utf-8")
    if MARK_START not in readme_text or MARK_END not in readme_text:
        sys.exit("[FATAL] README 缺少 price-diff 标记区")
    README.write_text(splice(readme_text, digest), encoding="utf-8")
    if README_ZH.exists():
        zh_text = README_ZH.read_text(encoding="utf-8")
        if MARK_START in zh_text and MARK_END in zh_text:
            README_ZH.write_text(splice(zh_text, digest), encoding="utf-8")
        else:
            print(f"[warn] {README_ZH.name} 缺少 price-diff 标记区，跳过该文件", file=sys.stderr)
    print(f"[ok] snapshot {args.date} saved ({len(models)} models), READMEs updated")
    commit(args.date)


if __name__ == "__main__":
    main()
