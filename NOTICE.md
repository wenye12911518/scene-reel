# 兼容来源与运行依赖

- 参考 [GPT-code-video-skills](https://github.com/zhenbai123/GPT-code-video-skills) 的 video-code-studio 分镜清单接口（仓库 MIT，含另行授权组件）。其 NOTICE 将逆向分析流程归功于 [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video)（Apache-2.0）。本项目仅读取 shots[].duration，未分发上述项目的代码、目录库、手册、模型或素材。
- [Pillow](https://github.com/python-pillow/Pillow/blob/main/LICENSE) 用于文字排版与逐帧绘制，遵循其 MIT-CMU 许可。由使用者安装。
- [FFmpeg](https://ffmpeg.org/legal.html) 通过独立进程编码。具体许可取决于构建选项，启用 libx264 的构建涉及 GPL。未打包 FFmpeg、x264、字体或音频。重新分发二进制文件前需单独核查。
- 原创部分包括分镜校验、动画绘制、时间轴、字幕、预览和数据联动。无上游隶属或背书关系。
