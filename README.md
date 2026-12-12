# 半夜闲叙·睡前小故事 — podcast RSS (GitHub Pages)

Self-hosted feed for Apple Podcasts / 小宇宙 / 喜马拉雅. Spotify excluded
(unavailable in mainland China).

Files: `feed.xml` (generated), `cover.jpg` (3000×3000), `epNN.mp3`, `make_feed.py`.

## Add an episode
1. Copy final MP3 here as `epNN.mp3` (ASCII name).
2. Append one dict to `EPISODES` in `make_feed.py` (guid `urn:banye-xianxu:epNN`,
   never reuse/change a guid; verify duration with ffprobe; keep the
   “本节目由 AI 配音” line in the description).
3. Run `python3 make_feed.py`, commit, push. Directories poll the feed and
   pick the episode up automatically.

## Before first publish (TODO)
- Replace `OWNER_EMAIL` placeholder in `make_feed.py` with the user's public
  email, regenerate.
- Confirm repo name / `BASE_URL`, create the GitHub repo, enable Pages,
  push. Feed URL then: `<BASE_URL>/feed.xml`.
- Submit feed URL to Apple Podcasts Connect (user Apple ID), 小宇宙， 喜马拉雅.
