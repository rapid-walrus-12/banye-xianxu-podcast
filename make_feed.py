#!/usr/bin/env python3
"""Generate feed.xml for 半夜闲叙·睡前小故事 (stdlib only).

Add an episode: copy its MP3 into this folder as epNN.mp3, append one dict
to EPISODES (newest last; output is newest-first), rerun `python3 make_feed.py`.
Never change an existing episode's guid.
"""
import os
from email.utils import format_datetime
from datetime import datetime, timezone, timedelta
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- Confirmed by user 2026-12-12 ----
OWNER_EMAIL = "15498878@qq.com"   # user's public email (Apple/小宇宙 verification mails go here)
BASE_URL = "https://rapid-walrus-12.github.io/banye-xianxu-podcast"

SHOW = {
    "title": "半夜闲叙·睡前小故事",
    "link": BASE_URL + "/",
    "language": "zh-cn",
    "author": "半夜闲叙",
    "owner_name": "半夜闲叙",
    "category": "Society &amp; Culture",
    "explicit": "no",
    "type": "episodic",
    "description": ("深夜情绪陪伴＋睡眠实操。每周一个睡前小故事，陪独居、加班、"
                    "睡不着的你，把这一天慢慢放下。听完就把手机扣过去，好好睡一觉。"
                    "\n\n本节目由 AI 配音。"),
}

AI_NOTE = "\n\n本节目由 AI 配音。"

EPISODES = [
    {
        "episode": 1,
        "title": "周日晚上，那壶水烧开了七次",
        "file": "ep01.mp3",
        "guid": "urn:banye-xianxu:ep01",  # permanent, never change
        "pubdate": datetime(2026, 11, 29, 22, 0, tzinfo=timezone(timedelta(hours=8))),
        "duration": "06:13",  # 372.7s verified by ffprobe
        "description": ("周日晚上十一点，你躺下了，脑子还开着。明天的会、没回的消息、"
                        "会上那句越想越不妥的话，排着队在你脑子里开会。\n\n"
                        "今晚不讲方法，也不讲道理。只讲一个怪习惯：有个姑娘一到周日失眠，"
                        "就去厨房烧水，一晚上能烧七壶，烧开了就倒掉，一口也不喝。\n\n"
                        "她到底在等什么？闭上眼睛听。\n\n"
                        "00:00 开场：周日晚上十一点，脑子还开着\n"
                        "01:02 故事开始：数羊数到三百多只\n"
                        "01:51 烧水的习惯：烧开了就倒掉\n"
                        "02:59 有天夜里：妈妈半夜起来烧水\n"
                        "04:00 水壶跳闸：厨房忽然安静下来\n"
                        "04:24 她忽然明白：等的不是水开\n"
                        "05:39 晚安：把被子往上拉一点" + AI_NOTE),
    },
    {
        "episode": 2,
        "title": "凌晨两点的便利店",
        "file": "ep02.mp3",
        "guid": "urn:banye-xianxu:ep02",  # permanent, never change
        "pubdate": datetime(2026, 12, 6, 22, 24, tzinfo=timezone(timedelta(hours=8))),
        "duration": "07:23",  # 443.17s verified by ffprobe
        "description": ("凌晨两点，你又醒了。\n\n"
                        "不是被吵醒的，就是睡着睡着，眼睛自己睁开了。楼下那家 24 小时"
                        "便利店还亮着灯——推门进去，关东煮的热气、店员小满的一声“凌晨好”、"
                        "夜班司机老周的一瓶热乌龙茶，还有最后两瓶温牛奶。\n\n"
                        "原来在那些以为只剩自己一个人的夜里，这座城市从来没有完全睡着。"
                        "总有一盏灯为你亮着，也总有人同样醒着，陪你把这段最安静的时间，"
                        "慢慢熬过去。\n\n"
                        "今晚的故事很短，听完就把手机扣过去，好好睡一觉。\n\n"
                        "00:00 开场：凌晨两点，我又醒了\n"
                        "00:39 推门进便利店：关东煮与一声“凌晨好”\n"
                        "01:55 老周进门：一瓶热乌龙茶\n"
                        "06:31 晚安段：总有一盏灯为你亮着\n"
                        "07:18 结尾" + AI_NOTE),
    },
    {
        "episode": 3,
        "title": "那件被风吹走的毛衣",
        "file": "ep03.mp3",
        "guid": "urn:banye-xianxu:ep03",  # permanent, never change
        "pubdate": datetime(2026, 12, 13, 22, 0, tzinfo=timezone(timedelta(hours=8))),
        "duration": "06:13",  # 372.76s verified by ffprobe (修订版8)
        "description": ("半夜下雨，你起来收过衣服吗？\n\n"
                        "有个姑娘，夜里睡不着，听见雨下起来了，想起阳台还晾着衣服。"
                        "她一件一件往下收，收到最后，发现少了一件——那件妈妈寄来的"
                        "旧毛衣，不见了。\n\n"
                        "她下楼去找，在一楼阿婆家门口，看见了那件毛衣。毛衣是干的，"
                        "一点没湿。\n\n"
                        "今晚的故事不长，讲一个雨夜里的小故事，和一个她一直没发现的"
                        "真相。\n\n"
                        "00:00 开场：雨夜十一点，你听见雨了吗\n"
                        "00:57 她住在三楼，雨下起来了\n"
                        "02:10 绳子上空了一个位置，毛衣不见了\n"
                        "02:56 下楼去找，声控灯一层一层亮起来\n"
                        "03:32 阿婆家门口的那件灰毛衣\n"
                        "04:30 原来一直有人在悄悄替她兜着底\n"
                        "05:40 晚安：你家楼下，是不是也有这样一盏温柔的灯\n\n"
                        "你家楼下，是不是也有这样一盏温柔的灯？哪怕一时没看见，"
                        "它也一直都在。或者，有没有一个人，悄悄替你兜过底？"
                        "评论区告诉我。\n\n"
                        "晚安，好好睡一觉，我们下期见。" + AI_NOTE),
    },
]

def main():
    items = []
    for ep in sorted(EPISODES, key=lambda e: e["episode"], reverse=True):
        path = os.path.join(HERE, ep["file"])
        length = os.path.getsize(path)
        url = f"{BASE_URL}/{ep['file']}"
        items.append(f"""    <item>
      <title>{escape(ep['title'])}</title>
      <description>{escape(ep['description'])}</description>
      <enclosure url="{url}" length="{length}" type="audio/mpeg"/>
      <guid isPermaLink="false">{ep['guid']}</guid>
      <pubDate>{format_datetime(ep['pubdate'])}</pubDate>
      <itunes:duration>{ep['duration']}</itunes:duration>
      <itunes:episode>{ep['episode']}</itunes:episode>
      <itunes:explicit>no</itunes:explicit>
    </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{escape(SHOW['title'])}</title>
    <link>{SHOW['link']}</link>
    <language>{SHOW['language']}</language>
    <description>{escape(SHOW['description'])}</description>
    <atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
    <itunes:author>{escape(SHOW['author'])}</itunes:author>
    <itunes:owner>
      <itunes:name>{escape(SHOW['owner_name'])}</itunes:name>
      <itunes:email>{OWNER_EMAIL}</itunes:email>
    </itunes:owner>
    <itunes:image href="{BASE_URL}/cover.jpg"/>
    <image>
      <url>{BASE_URL}/cover.jpg</url>
      <title>{escape(SHOW['title'])}</title>
      <link>{SHOW['link']}</link>
    </image>
    <itunes:category text="{SHOW['category']}"/>
    <itunes:explicit>{SHOW['explicit']}</itunes:explicit>
    <itunes:type>{SHOW['type']}</itunes:type>
{chr(10).join(items)}
  </channel>
</rss>
"""
    out = os.path.join(HERE, "feed.xml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(feed)
    print("wrote", out)

if __name__ == "__main__":
    main()
