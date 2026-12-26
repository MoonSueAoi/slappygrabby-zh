# -*- coding: utf-8 -*-
"""
Slappy & Grabby 简体中文仓库：从上游 repo.json 生成汉化版 repo.json。

用法：
    python src/build_repo.py            # 在线拉取上游 repo.json 后生成
    python src/build_repo.py --offline  # 用 src/upstream_repo.json 缓存生成

输入：
    src/zh_overlay.json       仓库清单的中文覆盖层（Punchline / Description / Tags / Name）
    src/zh_download_url.txt   可选：自己托管的汉化版 zip 直链（例如 GitHub Releases 资产），
                              填了之后三个 DownloadLink* 都指向它；留空/不存在则沿用上游官方链接
输出：
    repo.json
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(__file__).resolve().parent
OVERLAY_PATH = SRC / "zh_overlay.json"
URL_PATH = SRC / "zh_download_url.txt"
VERSION_PATH = SRC / "zh_version.txt"
CACHE_PATH = SRC / "upstream_repo.json"
UPSTREAM_URL = "https://raw.githubusercontent.com/CandyAppleUwU/SlappyGrabby/main/repo.json"

OVERLAY_KEYS = ("Name", "Punchline", "Description", "Tags")


def fetch_upstream() -> list[dict]:
    req = urllib.request.Request(UPSTREAM_URL, headers={"User-Agent": "SlappyGrabby-zh-repo/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    CACHE_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def load_upstream(offline: bool) -> tuple[list[dict], str]:
    if not offline:
        try:
            return fetch_upstream(), "upstream"
        except Exception as exc:
            print(f"[warn] 拉取上游失败：{exc}，尝试使用本地缓存", file=sys.stderr)
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8-sig")), "cache"
    raise SystemExit("没有可用数据：既无法联网，也没有 src/upstream_repo.json 缓存")


def read_download_url() -> str:
    if not URL_PATH.exists():
        return ""
    for line in URL_PATH.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return ""


def read_pinned_version() -> str:
    """汉化包自己的版本号（src/zh_version.txt 一行）。填了之后清单版本固定为它，
    不再跟随上游 repo.json（否则上游一发新版、我们还没重编时，清单版本会大于汉化包内版本 → Dalamud 报安装失败）。"""
    if not VERSION_PATH.exists():
        return ""
    for line in VERSION_PATH.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()

    upstream, source = load_upstream(args.offline)
    overlay = json.loads(OVERLAY_PATH.read_text(encoding="utf-8-sig"))
    custom_url = read_download_url()
    pin = read_pinned_version()

    result: list[dict] = []
    for entry in upstream:
        internal = entry.get("InternalName", "")
        zh = overlay.get(internal)
        merged = dict(entry)
        if zh:
            for key in OVERLAY_KEYS:
                if key in zh:
                    merged[key] = zh[key]
            print(f"[ok] {internal} 已汉化")
        else:
            print(f"[skip] {internal} 没有汉化条目，保持原文")
        result.append(merged)

    if custom_url:
        for m in result:
            m["DownloadLinkInstall"] = custom_url
            m["DownloadLinkUpdate"] = custom_url
            m["DownloadLinkTesting"] = custom_url
        print(f"[ok] 下载地址 -> 自托管汉化包 {custom_url}")

    if custom_url and pin:
        up_ver = upstream[0].get("AssemblyVersion") if upstream else ""
        for m in result:
            m["AssemblyVersion"] = pin
            m["TestingAssemblyVersion"] = pin
        note = f"（上游当前为 {up_ver}；清单版本固定为汉化包版本，避免上游更新后汉化包版本不匹配）" if up_ver != pin else ""
        print(f"[ok] 清单版本 -> {pin}{note}")

    # 自检：内部名 / API 等级必须与上游一致；用自托管 zip 时版本/下载链接由我们自己控制
    check = ["InternalName", "DalamudApiLevel"]
    if not custom_url:
        check += ["AssemblyVersion", "TestingAssemblyVersion", "DownloadLinkInstall", "DownloadLinkUpdate", "DownloadLinkTesting"]
    for up, zh in zip(upstream, result):
        for key in check:
            if up.get(key) != zh.get(key):
                print(f"[error] 字段 {key} 与上游不一致", file=sys.stderr)
                return 1

    out = ROOT / "repo.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[write] {out}（数据来源：{source}）")
    print("[check] 关键字段与上游一致")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
