#!/usr/bin/env python3
"""抓取 iptv-org 公开直播源，生成精选 m3u 与 sources.json。"""
import json
import re
import time
import urllib.request

BASE = "https://iptv-org.github.io/iptv/"
RAW = "https://raw.githubusercontent.com/yangfan1218/iptv-subscriptions/main/"
UA = {"User-Agent": "Mozilla/5.0 (compatible; iptv-subscriptions/1.0)"}
SPECS = [
    ("countries/cn.m3u", "live-cn.m3u", "中文直播 · 中国大陆频道"),
    ("languages/zho.m3u", "live-zho.m3u", "中文直播 · 华语（按语言）"),
    ("countries/jp.m3u", "live-jp.m3u", "日本本地频道"),
    ("categories/movies.m3u", "channels-movie.m3u", "24 小时电影频道"),
]
UPSTREAM = [
    ("iptv-org 全量", "https://iptv-org.github.io/iptv/index.m3u"),
    ("中国大陆", "https://iptv-org.github.io/iptv/countries/cn.m3u"),
    ("日本", "https://iptv-org.github.io/iptv/countries/jp.m3u"),
    ("华语·按语言", "https://iptv-org.github.io/iptv/languages/zho.m3u"),
    ("电影频道", "https://iptv-org.github.io/iptv/categories/movies.m3u"),
    ("经典老片", "https://iptv-org.github.io/iptv/categories/classic.m3u"),
    ("新闻", "https://iptv-org.github.io/iptv/categories/news.m3u"),
    ("体育", "https://iptv-org.github.io/iptv/categories/sports.m3u"),
    ("少儿", "https://iptv-org.github.io/iptv/categories/kids.m3u"),
    ("Free-TV 画质优先精选", "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8"),
]


def fetch(url, tries=4):
    err = None
    for i in range(tries):
        try:
            return urllib.request.urlopen(
                urllib.request.Request(url, headers=UA), timeout=90
            ).read().decode("utf-8", "ignore")
        except Exception as exc:
            err = exc
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"{url}: {err}")


def build(text):
    lines = text.splitlines()
    out, seen = [], set()
    for i, line in enumerate(lines):
        if not line.startswith("#EXTINF") or i + 1 >= len(lines):
            continue
        url = lines[i + 1].strip()
        if not re.match(r"^https?://", url) or "[Geo-blocked]" in line:
            continue
        name = re.sub(r"\s*\[.*?\]|\s*\(\d+p\)", "", line.split(",", 1)[-1]).strip().lower()
        if name in seen:
            continue
        seen.add(name)
        out.append((line, url))
    out.sort(key=lambda x: 0 if x[1].startswith("https://") else 1)
    return out


def main():
    curated = []
    for src, outfile, title in SPECS:
        text = fetch(BASE + src)
        raw = len(re.findall(r"^#EXTINF", text, re.M))
        items = build(text)
        with open(outfile, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("#EXTM3U\n")
            fh.write(f"# {title} | source: iptv-org/iptv/{src}\n")
            fh.write("# 过滤: 去重、剔除 [Geo-blocked]、HTTPS 优先 | 每日自动刷新\n")
            for info, url in items:
                fh.write(f"{info}\n{url}\n")
        https = sum(1 for _, u in items if u.startswith("https://"))
        curated.append({"name": title, "file": outfile, "url": RAW + outfile,
                        "channels": len(items), "https": https, "upstream_raw": raw})
        print(f"{outfile}: {raw} -> {len(items)} ({https} https)")

    doc = {"updated": time.strftime("%Y-%m-%d"),
           "note": "仅收录公开可访问的免费频道流（iptv-org / Free-TV），不含点播采集接口。",
           "self_hosted": curated,
           "upstream": [{"name": n, "url": u} for n, u in UPSTREAM],
           "epg": "https://github.com/iptv-org/epg"}
    with open("sources.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()