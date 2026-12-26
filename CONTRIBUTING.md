# Contributing to Scene Reel / 贡献指南

Search [Issues](https://github.com/wenye12911518/scene-reel/issues) before opening a report. Include FFmpeg version, frame size, font name and a fictional scene. Use synthetic data only. See [SECURITY.md](SECURITY.md) for sensitive reports.

反馈前先搜索已有问题。请提供FFmpeg 版本、帧尺寸、字体名称与虚构分镜。只用虚构数据，敏感问题参阅安全说明。

## Local checks / 本地验证

Use an isolated Python 3.12 environment in the project root. Install FFmpeg with libx264 and replace the Linux font path below with a licensed local font. 先安装带 libx264 的 FFmpeg，并按需替换字体路径。
在仓库根目录运行，重复试验时用新的输出目录。

~~~sh
python -m pip install -r requirements.txt
python -B -m unittest -v
python -B reel.py demo.json output --font /usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc
~~~

Watch the three scenes from demo.json rendered with captions at 24 fps. 查看由 demo.json 渲染的三段带字幕画面，每秒 24 帧。

Fork the project and work on a topic branch. Add a regression test for changed behavior. Submit one focused pull request with commands, expected output and actual results. Update both READMEs for user-visible changes. Keep local reports and generated media out of commits.

从个人分支发起单一主题的 PR。行为改变需补回归测试，列出命令和实际结果，用户可见变化请同步中英文说明。不要提交本地报告和生成文件。
