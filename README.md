# Scene Reel · 把数据分镜做成短片

用 Codex 或其他获许可的助手按 demo.json 编排分镜，再由本地渲染器生成动画百分比、字幕、进度条和预览拼图。渲染本身无需模型或 API。适合数据解说与复盘，暂不生成写实人物、任意场景或语音。

**配合 Viral Lens 使用**　把历史表现异常的记录直接变成数据卡。分镜携带必要数字，省去二次录入。[联动教程、实测样例与 AI 提示词](WORKFLOW.md)

## 快速开始

使用 Python 3.12，安装带 libx264 的 FFmpeg 并将其加入 PATH。以下字体名适用于装有微软雅黑的 Windows，其他环境指定本机有权使用的中文字体路径。

~~~sh
python -m pip install -r requirements.txt
python reel.py demo.json output --font msyh.ttc
python -B -m unittest
~~~

输出目录须为新路径。默认生成 540×960、24 fps 的 film.mp4、独立 film.srt 与 preview.png。字幕也绘制在画面上，播放时无需重复加载。--wide 改为 960×540。--wav voice.wav 可混入本地 PCM WAV，短音频补静音，过长则停止。--manifest shots_manifest.json 使用外部 shots 数组各项的 duration 秒数覆盖时长，镜头数须相等。仅使用可信本地输入。

每个 scenes 元素需要 title、caption、percent（0 到 100，显示一位小数）、seconds（0.5 至 30）。每片 1 至 60 镜，时长取整到最近帧。标题和说明各限两行，请按预览精简。先核实字体、配音与数据授权。编码失败时不要使用残留文件，重新选择输出目录。

可选 Skill 位于 skills/scene-reel。原创代码采用 [MITNC-1.0](LICENSE)，含使用主体限制。[依赖与致谢](NOTICE.md)

## 本地部署与配置 · 数据动画制作

[English](README_EN.md) · [安全说明](SECURITY.md) · [来源声明](NOTICE.md) · [许可](LICENSE)

分镜 JSON → 校验与断行 → Pillow 绘制 → FFmpeg 编码 → MP4、SRT 与预览

解压后进入项目目录。安装 Python 3.12，按 requirements.txt 安装 Pillow。另备支持 libx264 的 FFmpeg 与有授权的字体。文案不接受尖括号或控制字符。 建议在独立虚拟环境中运行。无需服务器、账户、API 或后台服务。.env.example 列出可选的解释器设置，程序不会自动读取文件。PowerShell 可执行 $env:PYTHONUTF8='1'。先在本地运行 python -B -m unittest，再按下列示例验证。

~~~sh
python -m pip install -r requirements.txt
python reel.py demo.json output --font msyh.ttc
~~~

仅使用可信的字体、音频和分镜。检查旁白、字幕、画面与转码器来源。不要在公共目录处理私人素材。 运行结果请存到仓库外或 private/。命令行功能无需智能体。MITNC-1.0 对使用主体有限制，见 [协议来源](https://github.com/the-shop/mitnc/blob/main/versions/MITNC-1.0/LICENSE)。
