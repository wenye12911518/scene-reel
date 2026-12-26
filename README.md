# Scene Reel · 把数据分镜做成短片

[![Tests](https://github.com/wenye12911518/scene-reel/actions/workflows/tests.yml/badge.svg)](https://github.com/wenye12911518/scene-reel/actions/workflows/tests.yml) · [English](README_EN.md)

使用 [Codex Practical Skills](https://github.com/wenye12911518/codex-practical-skills) 对本项目进行打包、解包和单元测试。[查看发布验证与 4 秒短片复现步骤](https://github.com/wenye12911518/codex-practical-skills/blob/main/CASE_STUDY.md)。

用 Codex 或其他获许可的助手按 demo.json 编排分镜，再由本地渲染器生成动画百分比、字幕、进度条和预览拼图。渲染本身无需模型或 API。适合数据解说与复盘，暂不生成写实人物、任意场景或语音。

## 与 Viral Lens 联动

用 [Viral Lens](https://github.com/wenye12911518/viral-lens) 从视频统计中生成 `story.json`，替代手写的 `demo.json`。Scene Reel 只读取分镜，不需要原始 CSV。

将两个项目目录命名为 `viral-lens` 和 `scene-reel`，放在同一父目录。**在父目录运行**以下命令。准备 Python 3.12 和支持 libx264 的 FFmpeg，将 FFmpeg 加入 PATH。Windows 示例使用微软雅黑，其他环境请将 `msyh.ttc` 换成有权使用的中文字体路径。再次运行时将所有 `run01` 换成新目录名。

~~~sh
python -m pip install -r scene-reel/requirements.txt
python viral-lens/lens.py viral-lens/demo.csv run01/analysis
python scene-reel/reel.py run01/analysis/story.json run01/vertical --font msyh.ttc
python scene-reel/reel.py run01/analysis/story.json run01/horizontal --font msyh.ttc --wide
~~~

示例第 6 条记录的播放量为历史中位数的 **8.2 倍**，收藏率为 **5%**（41 ÷ 820）。`run01/vertical` 和 `run01/horizontal` 各生成一段 4 秒的 `film.mp4`、字幕 `film.srt` 和预览图 `preview.png`。

若自有数据没有生成 `story.json`，检查同组是否有至少 5 条历史记录、是否填写观察小时，以及入选的异常增长记录是否有收藏数。可先用 `scene-reel/demo.json` 测试渲染。[查看联动教程和 AI 提示词](WORKFLOW.md)

## 快速开始

使用 Python 3.12，安装带 libx264 的 FFmpeg 并将其加入 PATH。以下字体名适用于装有微软雅黑的 Windows，其他环境指定本机有权使用的中文字体路径。

~~~sh
python -m pip install -r requirements.txt
python reel.py demo.json output --font msyh.ttc
python -B -m unittest
~~~

输出目录须为新路径。默认生成 540×960、24 fps 的 film.mp4、独立 film.srt 与 preview.png。字幕也绘制在画面上，播放时无需重复加载。--wide 改为 960×540。--wav voice.wav 可混入本地 PCM WAV，短音频补静音，过长则停止。--manifest shots_manifest.json 使用外部 shots 数组各项的 duration 秒数覆盖时长，镜头数须相等。仅使用可信本地输入。

每个 scenes 元素需要 title、caption、percent（0 到 100，显示一位小数）、seconds（0.5 至 30）。每片 1 至 60 镜，时长取整到最近帧。标题和说明各限两行，请按预览精简。先核实字体、配音与数据授权。编码失败时不要使用残留文件，重新选择输出目录。

可选 Skill 位于 skills/scene-reel。原创代码采用 [MIT 许可证](LICENSE)。[依赖与致谢](NOTICE.md)

## 本地部署与配置 · 数据动画制作

[English](README_EN.md) · [安全说明](SECURITY.md) · [来源声明](NOTICE.md) · [许可](LICENSE)

分镜 JSON → 校验与断行 → Pillow 绘制 → FFmpeg 编码 → MP4、SRT 与预览

解压后进入项目目录。安装 Python 3.12，按 requirements.txt 安装 Pillow。另备支持 libx264 的 FFmpeg 与有授权的字体。文案不接受尖括号或控制字符。 建议在独立虚拟环境中运行。无需服务器、账户、API 或后台服务。.env.example 列出可选的解释器设置，程序不会自动读取文件。PowerShell 可执行 $env:PYTHONUTF8='1'。先在本地运行 python -B -m unittest，再按下列示例验证。

~~~sh
python -m pip install -r requirements.txt
python reel.py demo.json output --font msyh.ttc
~~~

仅使用可信的字体、音频和分镜。检查旁白、字幕、画面与转码器来源。不要在公共目录处理私人素材。 运行结果请存到仓库外或 private/。命令行功能无需智能体。

## 版本与演示 · v1.0.1

查看由 demo.json 渲染的三段带字幕画面，每秒 24 帧。

[下载与校验](https://github.com/wenye12911518/scene-reel/releases/tag/v1.0.1) · [MP4](https://github.com/wenye12911518/scene-reel/releases/download/v1.0.1/demo.mp4) · [PNG](https://github.com/wenye12911518/scene-reel/releases/download/v1.0.1/preview.png)

![查看由 demo.json 渲染的三段带字幕画面，每秒 24 帧。](https://github.com/wenye12911518/scene-reel/releases/download/v1.0.1/preview.png)

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md)
