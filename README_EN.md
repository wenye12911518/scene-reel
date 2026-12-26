# scene-reel

[![Tests](https://github.com/wenye12911518/scene-reel/actions/workflows/tests.yml/badge.svg)](https://github.com/wenye12911518/scene-reel/actions/workflows/tests.yml) · [中文](README.md)

[Codex Practical Skills](https://github.com/wenye12911518/codex-practical-skills) packaged this project for a [release check](https://github.com/wenye12911518/codex-practical-skills/blob/main/CASE_STUDY.md) covering extraction, unit tests and a four-second render.

Render percentage cards, captions and an animated progress bar from local storyboards.

JSON → layout → Pillow frames → FFmpeg → video, captions and contact sheet

## Local setup

Extract the archive, enter the project folder and use an isolated Python environment. Requires Python 3.12, Pillow per requirements.txt, FFmpeg with libx264 on PATH and a licensed font. Replace the Windows font name with a suitable font path. Supply 1–60 scenes with title, caption, percent (0–100) and seconds (0.5–30). Avoid angle brackets and control characters. Use a fresh folder. Output is 540×960 at 24 fps. Add --wide for 960×540, --wav for local PCM narration or --manifest for matching shots with duration in seconds. Review preview.png, film.srt and film.mp4.

~~~sh
python -m pip install -r requirements.txt
python reel.py demo.json output --font msyh.ttc
python -B -m unittest
~~~

No account, service, API key or cloud assistant is required for the CLI. Optional Python settings in .env.example must be set in the shell. The application does not load dotenv files. Keep private data outside the repository. Only use trusted fonts, audio, storyboards and encoder builds. Inspect speech and captions before sharing.

## Build storyboards with Viral Lens

[Viral Lens](https://github.com/wenye12911518/viral-lens) converts video metrics into `story.json`. Use it in place of `demo.json` so the renderer never needs the original CSV.

Place `viral-lens` and `scene-reel` side by side. **Run from their parent directory** with Python 3.12 and FFmpeg with libx264 on PATH. Replace the Windows font name `msyh.ttc` with a licensed font supporting Chinese if needed. Replace every occurrence of `run01` with a fresh directory name on repeat runs.

~~~sh
python -m pip install -r scene-reel/requirements.txt
python viral-lens/lens.py viral-lens/demo.csv run01/analysis
python scene-reel/reel.py run01/analysis/story.json run01/vertical --font msyh.ttc
python scene-reel/reel.py run01/analysis/story.json run01/horizontal --font msyh.ttc --wide
~~~

Demo row 6 has **8.2×** the historical median views and a **5%** save rate (41 of 820). Each of `run01/vertical` and `run01/horizontal` contains a four-second `film.mp4`, subtitles (`film.srt`) and a preview (`preview.png`).

No `story.json` with your own data? Check for at least five earlier records in the same group, known observation hours and a save count on a shortlisted spike. To test rendering independently, use `scene-reel/demo.json`. [Extended workflow in Chinese](WORKFLOW.md)

Original work is under the [MIT License](LICENSE). See [credits](NOTICE.md), [security](SECURITY.md) and [Chinese documentation](README.md).

## Release and demo · v1.0.1

Watch the three scenes from demo.json rendered with captions at 24 fps.

[Downloads and checksums](https://github.com/wenye12911518/scene-reel/releases/tag/v1.0.1) · [MP4](https://github.com/wenye12911518/scene-reel/releases/download/v1.0.1/demo.mp4) · [PNG](https://github.com/wenye12911518/scene-reel/releases/download/v1.0.1/preview.png)

![Watch the three scenes from demo.json rendered with captions at 24 fps.](https://github.com/wenye12911518/scene-reel/releases/download/v1.0.1/preview.png)

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)
