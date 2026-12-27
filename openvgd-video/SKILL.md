---
name: openvgd-video
description: Produces Brazilian Portuguese vertical gaming countdowns from Open Video Game Data (OpenVGD) lists. Use for Top 15 shorts, reels or rankings with gameplay for every game, verified commentary on what made each title stand out at release, and bilingual Voice Studio narration.
---

# Open Video Game Data countdown

Make a finished 9:16 video. Default to the top 15 critics' picks in descending rank order, ending at #1. Follow explicit changes to platform, length or count. Use Brazilian Portuguese for the audience and English pronunciation for game names.

## Prepare the episode

Locate the video workspace (usually a sibling project named fotossintese containing render.mjs and narracao.json). Keep every episode in a fresh folder there. Resolve SKILL to this skill directory. Run from the video workspace with Python 3.10+ and curl supporting --retry-all-errors.

```sh
python SKILL/scripts/prepare.py "LIST_URL" EPISODE --top 15
```

- For offline replay append `--input SNAPSHOT_FOLDER` with final.json and critic.json. Retain both snapshots, the sync date and audit.csv. Use the URL of the requested list.
- Inspect episode.json. The array already follows countdown order. Preserve topWinnersByCritics order even for ties. The position field on a source item is local to that list. Count critic lists only. The final wrapper's totalItems can include community lists.
- On disagreement, check snapshot freshness, pagination, duplicate lists and the public page before continuing. Never fill missing ranks or silently change the denominator. Verify releaseYear against the first release and label a platform-specific date separately if relevant.
- Fill fact, fact_url, footage_url, player and permission per game. Keep title canonical for screen and captions. Adjust spoken_title only for pronunciation.

## Write and record

When available, use the first and last cues of ps1/saida/PS1-Top15-v6.srt as the exact Portuguese wording template. Update the list name and both counts.

- Open with the Brazilian Portuguese equivalent of “This is the list of the [N] best [platform] games, based on [M] sources.” Start directly with the list. Spell numbers out for speech. Show every outlet across readable cards, mention a few aloud and include every URL in the source notes.
- Speak the Portuguese ordinal and English title, then give one or two short sentences in Brazilian Portuguese. For every game, including the winner, identify its strongest documented achievement and explain why it impressed players at the time. Aim for 7–10 seconds per entry and adapt to natural speech and the requested runtime.
- Pick a specific breakthrough in design, technology or presentation, a significant record or award, or a documented influence. Connect it to what players could see, feel or do. For example, “Em Burnout 3, jogar um rival contra o muro aumentava a barra de turbo. Bater virou estratégia de corrida.” Skip unrelated trivia, plot summaries, generic praise, isolated controls and repetitions of the ranking.
- Verify the achievement and its significance against developer interviews, publisher archives, award records or credible reporting. Distinguish later milestones from launch achievements. Check dates, platforms and scope before claiming a first or record. Credit the evidence separately from the ranking and gameplay.
- Close aloud with the Brazilian Portuguese equivalent of “For more lists, see Open Video Game Data.” Show openvideogamedata.com with a moving fan of three covers for about four seconds.
- Save EPISODE/lines.json as a flat object in playback order. Use intro, sources, then rank15, game15, fact15 through rank1, game1, fact1, then outro. Each value is plain spoken text. Maintain canonical caption text separately.
- Check the local Voice Studio health endpoint on port 3900, Python requests, FFmpeg, authorized reference audio and model usage terms. The helper targets OmniVoice. For commercial work verify licensing and switch to an appropriately licensed engine when necessary.

```sh
python SKILL/scripts/voice.py . EPISODE/lines.json rank15 game15 fact15
python SKILL/scripts/voice.py . EPISODE/lines.json
```

Only game IDs use English. Both languages share audio/voz-ref.wav, voz.ref_text from narracao.json and one seed. Listen across both joins before generating the rest. Check timbre, pace, number pronunciation and clipped syllables. Pass changed IDs explicitly to replace their WAVs. A run without IDs skips existing clips. Keep voice samples private.

## Build the edit

Use the existing Playwright canvas and FFmpeg workflow. In fotossintese, inspect ps1/v2/scene.html and ps1/v2/render.mjs for drawing and capture, ps1/v5/mix.py and ps1/v5/footer.mjs for timing and credits, and ps1/v6/end.mjs for the closing card. Adapt these into the new folder. Replace fixed game IDs, counts, paths, timing and copy with episode data. Never run old episode exports in place.

- Show real gameplay throughout every ranked entry, including ties and the winner. Choose active player-controlled footage that illustrates the commentary whenever possible. Keep authorized cover art and charts as supporting graphics. Menus, loading screens, cutscenes, stills and animated covers do not count as gameplay.
- Prefer the original release on the ranked platform. If unavailable, seek other authorized sources, then a faithful port or remaster of the same game showing the original feature. Respect any original-platform-only request. Identify alternate editions and platforms on screen, in the source notes and in the delivery message. If footage is still missing, report the affected titles and request suitable clips. Keep the edit marked as a draft until every game is covered.
- Check the actual platform, uploader, reuse terms and underlying rights. For World of Longplays check [its FAQ](https://longplays.org/infusions/faq/faq.php?cat_id=1) and individual exceptions. Credit the player, channel and longplays.org on screen and in the post. Strip gameplay audio with `-map 0:v:0 -an`.
- Draw at 1080×1920, 30 fps. Use #07070f, #a78bfa and #67e8f9, Space Grotesk headings and Inter labels. Keep text clear of social controls. For 4:3 footage use a 936×702 window at (72,228) with credit below. Preserve aspect ratio for other formats.
- Animate cover entrances, rank changes and a segmented presence bar. Always show rank, readable title, year, citations out of source_count and presence percentage. Add a small tie label only where tied is true. Keep scores and methodology off screen and out of narration.
- Measure the actual trimmed WAVs. Start with gaps of 100 ms after rank, 85 ms after title and 150 ms after fact. Derive scene boundaries, subtitle cues and sound effects from the same timeline. Shorten long lines before speeding up speech.
- Generate original instrumental music and transitions using Sound by default. Try a light arcade breakbeat around 128 BPM, soft UI clicks and a distinct podium cue. Start near −16 LUFS for voice and −27 LUFS for music. Duck under speech and check the final true peak near −1.6 dBTP.

## Verify and deliver

Export an H.264 yuv420p MP4 with AAC stereo 48 kHz and faststart, matching UTF-8 SRT, audit.csv, source notes, cover frame and a concise post caption including credits. Keep them outside the skill.

```sh
ffprobe -v error -show_streams -show_format EPISODE/final.mp4
ffmpeg -v error -xerror -i EPISODE/final.mp4 -f null -
```

Compare the final video with every rank in the audit. Check the start, middle and end of each entry for active, correctly matched gameplay, frozen frames, loops and edition credits. Confirm each comment explains a sourced achievement and why it mattered. Check tie markers, long titles, percentage bars and subtitle timing. Listen through the final mix, including all language changes and the full closing line.

Publish only when explicitly requested for this episode. Use the requested accounts and networks, original vertical framing, a legible cover frame, accurate synthetic-media disclosures and the required credits. Check for existing uploads before retrying. Verify each public link and distinguish pending review from live posts.

Export the vertical cover after the opening animation settles, with the full title and all three game boxes visible. Record its timestamp. Upload the image where supported or select the matching frame in the cover picker. Check the profile crop before publishing.

After processing, inspect the actual thumbnail in each public profile grid with autoplay inactive. Compare it with the exported cover. If a platform chose a different frame, edit the existing post and verify the grid again. On YouTube, check the published Short's details in Studio for a thumbnail upload control even if it was missing during upload. Preserve the original link and engagement. Report any unresolved mismatch or unavailable verification.
