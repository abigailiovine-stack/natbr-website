# "It's Time for Change" (60s) — sources, licenses, production notes

## On-screen statistics (verified 2026-10-08)

1. **"ABOUT 1 IN 3 U.S. BABIES IS BORN BY CESAREAN."** (on screen 31.0–37.6s)
   - Figure: 32.4% of U.S. births in 2024 were cesarean deliveries.
   - Source: CDC / National Center for Health Statistics, NVSS Birth Data page ("Percent cesarean delivery: 32.4%"), citing *Births: Final Data for 2024* (Osterman et al., National Vital Statistics Reports, published 6/9/2026).
   - URLs: https://www.cdc.gov/nchs/nvss/births.htm · https://stacks.cdc.gov/view/cdc/252440 · https://www.ncbi.nlm.nih.gov/books/NBK623381/

2. **"ABOUT 1 IN 100 U.S. HOSPITAL DELIVERIES INVOLVED SEVERE MATERNAL MORBIDITY IN 2021."** (on screen 41.5–47.9s)
   - Figure: 101.1 severe maternal morbidity (SMM) cases per 10,000 delivery stays in 2021, up from 72.0 in 2016 (National Inpatient Sample, a nationally representative sample). 101.1/10,000 ≈ 1 in 99.
   - Source: Reid LD. *Trends in Severe Maternal Morbidity Complications by Patient Characteristics, 2016–2021.* HCUP Statistical Brief #312. Agency for Healthcare Research and Quality, September 2024.
   - URL: https://hcup-us.ahrq.gov/reports/statbriefs/HCUP-SB312-508.pdf
   - Caveats: the 2021 rate includes COVID-19 cases. Without COVID-19 it was 87.2 per 10,000, which is still about 1 in 115. SMM counts serious complications at delivery; it does not show that the hospital or its care caused them. The caption states the rate only and makes no claim about cause.

## Audio
All audio was synthesized from scratch in Python/NumPy for this project (script: `build/render_audio.py`). No samples, loops, or third-party recordings were used.
- Elements: string-ensemble drone/pads (additive synthesis with chorus and vibrato), a solo low-string line, ticking clock, accelerating heartbeat (72 → 170 bpm, 14–38s), fetal-monitor beeps, IEC-style alarm bursts, IV drips, a wristband snap, paper and pen scratches, a door bang/whoosh with gurney rattle, NICU beeps and ventilator breath, rain with droplets, marionette-string creaks, a low rumble, and room tone and fluorescent hum.
- License: original work, dedicated to the public domain (CC0 1.0) / owned outright by the project.
- Mix: integrated loudness −17.6 LUFS, true peak −2.0 dBFS (measured on the final AAC). Audio cuts to silence at 55.0s for the end card.

## Visuals
- 17 stills were generated with Canva's AI image generator (Canva "generate-image" via Abby's connected Canva account). They are fictional clay-puppet characters, and no real people are depicted. The first still (home doorway) was used as the image reference for the mom/kids shots to keep the characters consistent.
- Animation, grade, grain, flicker, stop-motion "on twos" stutter, camera moves, captions and end card were all done in Python + ffmpeg (`build/render_video.py`).
- Fonts: Nimbus Sans Bold/Regular (URW base35 free font set, installed system font; text is rendered into the video, with no font file distributed).
- Canva's terms for AI-generated content apply to these images. Check Canva's current AI Product Terms before using the film in paid ads.

## Revision 2 (2026-10-08, 5:17–5:40 PM ET)
- Regenerated with Canva generate-image, using the same character descriptions and the shot-1 still as the character reference:
  - Shot 3: clay-textured wristband close-up with a plain band.
  - Shot 8: doctor leaning in; the background is now plainly stacked binders and paper towers, and mom has straight hair in a bun.
  - Shot 9: hand-only signature, five fingers, blurred form lines.
  - Shot 11: red alarm with worried staff at the bedside.
  - Shot 12: a single gurney through the doors, staff seen from behind.
  - Shot 15: mom matched to shots 1, 2, 4 and 8, and no longer pregnant.
- Audio: the same mix, except the end card is now true digital silence. Every decoded sample from 54.98s to 60s is zero. The audio hard-stop moved 50 ms earlier, from 55.00s to 54.95s, so the AAC codec's spill dies out before the end card.
- Replaced and rejected stills are kept in `stills/replaced/`. The unused copies also remain in Abby's Canva media library, because the Canva connector has no delete tool.

## Version 2 (Oct 8, 2026): about 90 s
- Files: hospital_harm_v2.mp4 (1920x1080, 90.5 s), NATBR_video_v2.mov (854x480 baseline/AAC/faststart, 7.2 MB), contact_sheet_v2.jpg
- Build: v2/build/timeline.py, render_v2.py, render_audio_v2.py (audio is still original synthesis, CC0)
- Stats and source lines are unchanged. The end card now ends with NATBR.ORG/CHANGE and stays fully silent from 85.5 s.
- New stills were generated with Canva AI (13). Motion is procedural: veins, pop-ups, drips, rain, string sway, tug jerks, push-ins and pull-back.

## Version 3 (Oct 8, 2026): 93.5 s
- Files: hospital_harm_v3.mp4 (1920x1080), NATBR_video_v3.mov (854x480 baseline/AAC/faststart, 7.5 MB), contact_sheet_v3.jpg
- Build: v3/build/timeline.py, render_v3.py, render_audio_v3.py, make_sign.py
- Removed the sleeping-kids shot. Added "A new mother arrives" and "They wait for her" (Canva AI, MAHXedNp1r0 and MAHXeXO8aVs).
- Shot 13 now uses a new five-finger signing still (MAHXef3gy1c). Shot 21 is reframed so the cluttered table is out of frame.
- The tower shot's hospital sign is now "POWERS AND PRINCIPALITIES / HOSPITAL", composited into the image.
- Stats and end card are unchanged. The end card is fully silent from 88.5 s.

## Version 4 (Oct 8, 2026): 87.0 s
- Files: hospital_harm_v4.mp4 (1920x1080), NATBR_video_v4.mov (854x480 baseline/AAC/faststart, 6.96 MB). The .mov was uploaded to Drive as "NATBR video v4.mov".
- Removed the C-section decision shot and the separate "new mother arrives" shot.
- "The next patient" (Canva MAHXeWtdCT8): doctor and nurse on strings in the foreground, with the red-haired new mother wheeled down the hall behind them, small and out of focus.
- Audio is v3's audio with the removed sections cut out using 60 ms crossfades. The end card is fully silent from 82.0 s.
