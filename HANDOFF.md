# Handoff: continue this work on the user's Windows PC

Read this first. You are now running ON the user's Windows PC (user: rknag), so run every
command yourself; do not ask the user to type commands. The user is a beginner and prefers
**Tamil** replies when they write in Tamil. Give one step at a time.

## Goal
GTA 6 releases Nov 19. The user wants: when chosen streamers go live, automatically make viral
vertical clips and post them to the user's Instagram, with only one phone tap to approve.
Legal route: Whop / Content Rewards clipping campaigns (streamers pay per view, #ad disclosure required).

## Repo location
The repo now lives at **`G:\Autoclip`** (branch `ccr-21cbc605-g8n41d`). The old
`C:\Users\rknag\AutoClip` copy was deleted on Nov 18 at the user's request. Work only in G:\Autoclip.

## Done (as of Nov 18)
- Tools: ffmpeg 9.0.2 and yt-dlp installed via winget (open a new shell or refresh PATH from
  Machine+User). Python 3.14 (`py -3.14`) has faster-whisper, opencv, pillow, numpy.
- Claude Code CLI at `C:\Users\rknag\.local\bin\claude.exe` (not on PATH; config.json points to it).
  Logged in, but **the sign-in expires Nov 23–26**: before then run `claude setup-token` (or
  `claude auth login`) so unattended AutoClip runs keep working.
- shorts-clipper skill works on Windows: venv at `%USERPROFILE%\.shorts-clipper\venv`
  (`Scripts\python.exe`). Fixed a Windows `C:` colon bug in its ffmpeg fontsdir
  (`scripts/render.py` `_filter_path`, `scripts/thumbs.py`). Set `CUDA_VISIBLE_DEVICES=-1`
  when transcribing (no cuBLAS on this PC).
- Test clips: 2 vertical 9:16 clips with captions in `G:\Autoclip\test-clips\gta5_gameplay-shorts`
  (from someone else's YouTube video, test only, never post). `test-clips/` is git-ignored.
- AutoClip: scripts switched from `py -3.12` to `py -3.14`; `autoclip.py` now reads JSON with
  `utf-8-sig` (PowerShell writes a BOM). `config.json` created: ntfy topic
  `autoclip-inpwyarzukco21h5` (reply topic `...-reply`), instagram_handle `@net_vigil.255.0`.
  The user subscribed in the ntfy phone app; a test notification arrived and the Approve tap
  reached the PC (autoclip.read_replies read it). `autoclip.py --check` prints ALL GOOD,
  but no streamer is enabled yet.

## Next steps (one at a time)
1. User joins a Whop / Content Rewards GTA clipping campaign and pastes the brief in chat.
   Put it in `autoclip\campaigns\streamer1\brief.txt`, fill `autoclip\streamers.json`
   (channel, platform, credit_handle, campaign_name, enabled=true), rerun `--check`.
2. User: Instagram → Professional (Creator) account, sign up at WoopSocial, connect Instagram.
   Then connect WoopSocial for the ai-clipping-skill.
3. Test autoclip.py against a channel that is live right now (recording, chunk cut, Claude clip,
   phone approval). Posting through WoopSocial was never tested.
4. Run `autoclip\register-autostart.ps1` (scheduled task at logon, sleep off on AC).
5. Before Nov 23: `claude setup-token` for unattended runs.

## Rules
- Never post without the user's approval; keep #ad on campaign clips; credit streamers.
- Don't post clips of streamers without a campaign or permission.
- Cutawan: user is frustrated with it. Drop it unless they ask.
