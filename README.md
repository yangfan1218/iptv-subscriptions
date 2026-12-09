# 免费视频源订阅

整理自 [iptv-org](https://github.com/iptv-org/iptv)、[Free-TV](https://github.com/Free-TV/IPTV) 这两个公开开源项目，只收录广播方公开发布的免费流。本仓库的列表由 GitHub Actions 每天自动重新抓取、过滤、提交。

## 本仓库订阅地址（每日自动刷新）

| 用途 | 订阅链接 |
| --- | --- |
| 中文直播 · 中国大陆 | https://raw.githubusercontent.com/yangfan1218/iptv-subscriptions/main/live-cn.m3u |
| 中文直播 · 华语（按语言） | https://raw.githubusercontent.com/yangfan1218/iptv-subscriptions/main/live-zho.m3u |
| 日本本地频道 | https://raw.githubusercontent.com/yangfan1218/iptv-subscriptions/main/live-jp.m3u |
| 24 小时电影频道 | https://raw.githubusercontent.com/yangfan1218/iptv-subscriptions/main/channels-movie.m3u |
| 源清单（含实时频道数） | https://raw.githubusercontent.com/yangfan1218/iptv-subscriptions/main/sources.json |

各级频道数每天都在变，具体数字看 `sources.json` 里的 `channels` 字段。

## 上游订阅（频道最全，官方直出）

| 用途 | 订阅链接 |
| --- | --- |
| 全量全球频道（11000+） | https://iptv-org.github.io/iptv/index.m3u |
| 华语（按语言） | https://iptv-org.github.io/iptv/languages/zho.m3u |
| 华语（按地区·中国大陆） | https://iptv-org.github.io/iptv/countries/cn.m3u |
| 日本 | https://iptv-org.github.io/iptv/countries/jp.m3u |
| 电影频道 | https://iptv-org.github.io/iptv/categories/movies.m3u |
| 经典老片 / 怀旧 | https://iptv-org.github.io/iptv/categories/classic.m3u |
| 新闻 | https://iptv-org.github.io/iptv/categories/news.m3u |
| 体育 | https://iptv-org.github.io/iptv/categories/sports.m3u |
| 少儿 | https://iptv-org.github.io/iptv/categories/kids.m3u |
| 画质优先精选（约 2200 个） | https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8 |

节目单（EPG）：https://github.com/iptv-org/epg

## 本仓库列表的过滤规则

1. 只保留 `http(s)` 直播流，去掉 `rtmp`、`rtsp`、`udp` 等兼容性差的协议。
2. 按频道名去重，同名多线路只留一条。
3. 剔除标记为 `[Geo-blocked]`（仅限本地区播放）的条目。
4. HTTPS 条目排在前面：iOS / tvOS 播放器（Infuse、APTV）不接受明文 HTTP，安卓盒子两者都行。

想改规则，直接改 `build.py`，下次 Actions 跑起来就按新规则生成。

## 播放器接入

- VLC：媒体 → 打开网络串流，粘贴 m3u 链接。
- Kodi：PVR IPTV Simple Client，M3U 播放列表地址填上面的链接。
- TVBox / 影视仓类：直播源填 m3u 地址。
- Apple 设备：APTV、Infuse 添加 M3U 播放列表。

## 需要注意

- 上游每天更新，本仓库每天跟着重建，但**失效频道无法靠过滤自动修复**——广播方关流了，列表里就只剩一条死链。
- 标 `[Not 24/7]` 的频道只在部分时段播出，点开黑屏属正常。
- 免费公开流随时可能下线、换地址或被地区锁；列表能打开不代表每个频道都能播。
- 关于点播（VOD）：公开合法、可以直接订阅的点播接口基本不存在，网上流传的「采集站 API」大多是未授权内容，本仓库不收录。要点播就走 Pluto TV、Plex、Samsung TV Plus、Tubi 这类广告支持的官方 App，或者在 Emby / Jellyfin 里挂自己的媒体库。
- 各地对公开流的观看权限规定不同，能不能看取决于所在地和频道方的授权，自行判断合规性。
