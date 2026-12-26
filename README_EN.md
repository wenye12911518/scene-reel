# scene-reel

Render percentage cards, captions and an animated progress bar from local storyboards.

JSON → layout → Pillow frames → FFmpeg → video, captions and contact sheet

## Local setup

Extract the archive, enter the project folder and use an isolated Python environment. Requires Python 3.12, Pillow per requirements.txt, FFmpeg with libx264 on PATH and a licensed font. Replace the Windows font name with a suitable font path. Supply 1–60 scenes with title, caption, percent (0–100) and seconds (0.5–30). Avoid angle brackets and control characters. Use a fresh folder. Output is 540×960 at 24 fps. Add --wide for 960×540, --wav for local PCM narration or --manifest for matching shots with duration in seconds. Review preview.png, film.srt and film.mp4. Substitute Viral Lens story.json for demo.json to render the analysis directly. [Workflow in Chinese](WORKFLOW.md).

~~~sh
python -m pip install -r requirements.txt
python reel.py demo.json output --font msyh.ttc
python -B -m unittest
~~~

No account, service, API key or cloud assistant is required for the CLI. Optional Python settings in .env.example must be set in the shell. The application does not load dotenv files. Keep private data outside the repository. Only use trusted fonts, audio, storyboards and encoder builds. Inspect speech and captions before sharing.

Original work is under [MIT + NO CLAUDE](LICENSE), which restricts eligible users. See [credits](NOTICE.md), [security](SECURITY.md) and [Chinese documentation](README.md).
