# 文本转视频 Skill 📹

一个强大的 Claude Skill，可以将文本内容转换为带语音和字幕的专业视频。

## 功能特性 ✨

- 🎙️ **高质量语音合成**：基于 MiniMax AI 的 TTS 技术
- 📝 **自动字幕生成**：智能分句，时间同步
- 🎬 **视频合成**：使用 ffmpeg 生成高质量视频
- 🎨 **自定义样式**：支持多种背景、字体、颜色
- 🌍 **多语言支持**：支持中文、英文等多种语言

## 快速开始 🚀

### 前置条件

1. **安装 ffmpeg**
   ```bash
   # macOS
   brew install ffmpeg

   # Linux (Ubuntu/Debian)
   sudo apt-get install ffmpeg

   # 验证安装
   ffmpeg -version
   ```

2. **配置 MiniMax MCP 服务器**

   编辑 `~/.claude/claude_desktop_config.json`：
   ```json
   {
     "mcpServers": {
       "MiniMax": {
         "command": "uvx",
         "args": ["minimax-mcp", "-y"],
         "env": {
           "MINIMAX_API_KEY": "your-api-key-here",
           "MINIMAX_MCP_BASE_PATH": "/Users/limbo/Downloads/minimax_output",
           "MINIMAX_API_HOST": "https://api.minimaxi.com"
         }
       }
     }
   }
   ```

3. **重启 Claude Desktop**

   配置修改后需要重启 Claude Desktop 使配置生效。

### 基本使用

在 Claude Code 中，直接描述你的需求：

```
帮我创建一个视频，内容是：
"欢迎来到我的频道，今天我们来学习如何使用 Claude Skill。"
```

Claude 会自动：
1. 列出可用语音
2. 让你选择合适的语音
3. 生成音频
4. 创建字幕
5. 合成视频
6. 输出视频路径

## 目录结构 📂

```
text-to-video/
├── SKILL.md                    # Skill 主配置文件
├── README.md                   # 本文件
├── examples.md                 # 详细使用示例
└── scripts/
    └── generate_subtitles.py   # 字幕生成工具
```

## 工具脚本 🛠️

### 字幕生成工具

`scripts/generate_subtitles.py` 可以独立使用来生成 SRT 字幕文件：

```bash
# 基本用法
python ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  "你的文本内容" \
  output.srt

# 从文件读取
python ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  --file input.txt \
  output.srt

# 自定义速度
python ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  --file input.txt \
  output.srt \
  --speed 6

# 查看帮助
python ~/.claude/skills/text-to-video/scripts/generate_subtitles.py --help
```

**参数说明**：
- `--file, -f`: 从文件读取文本
- `--speed, -s`: 朗读速度（字/秒），默认 5.0
- `--max-length, -m`: 单句最大长度，默认 50

## 使用场景 💡

### 1. 新闻播报
```
创建新闻播报视频：
"各位观众大家好，欢迎收看今日新闻..."
```

### 2. 教程讲解
```
生成编程教程视频：
"今天我们来学习 Python 的基础语法..."
```

### 3. 产品宣传
```
制作产品宣传视频：
"全新上市！我们的智能手表..."
```

### 4. 课程内容
```
创建在线课程视频：
"第一课：人工智能简介..."
```

## 自定义选项 🎨

### 背景颜色

```bash
# 黑色背景（默认）
color=c=black

# 蓝色背景
color=c=#1e3a8a

# 深灰色背景
color=c=#2d3748
```

### 字幕样式

```bash
# 字体大小
Fontsize=48

# 字体颜色（白色）
PrimaryColour=&HFFFFFF

# 对齐方式
Alignment=2  # 顶部居中
Alignment=5  # 中间居中
Alignment=10 # 底部居中

# 粗体
Bold=1

# 阴影
Shadow=2
```

### 视频分辨率

```bash
# Full HD
s=1920x1080

# HD
s=1280x720

# 4K
s=3840x2160
```

## 输出规格 📐

| 参数 | 默认值 | 说明 |
|------|--------|------|
| 分辨率 | 1920x1080 | Full HD |
| 视频编码 | H.264 | 兼容性好 |
| 音频编码 | AAC | 标准格式 |
| 帧率 | 25 fps | 流畅播放 |
| 比特率 | 自动 | 基于分辨率 |

## 常见问题 ❓

### Q: MCP 工具不可用怎么办？

**A**: 检查以下几点：
1. 确认 `~/.claude/claude_desktop_config.json` 配置正确
2. 确认 MINIMAX_API_KEY 已填写
3. 重启 Claude Desktop
4. 检查网络连接

### Q: ffmpeg 未安装？

**A**: 根据你的系统安装：
```bash
# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

### Q: 字幕显示乱码？

**A**: 确保字幕文件使用 UTF-8 编码：
```bash
iconv -f GBK -t UTF-8 subtitles.srt > subtitles_utf8.srt
```

### Q: 视频文件太大？

**A**: 降低分辨率或调整质量：
```bash
# 使用 720p 代替 1080p
-s 1280x720

# 调整 CRF 值（18-28，数值越大文件越小）
-crf 26
```

### Q: 音视频不同步？

**A**: 使用 ffprobe 获取精确音频时长：
```bash
ffprobe -i audio.mp3 -show_entries format=duration -v quiet -of csv="p=0"
```

## 进阶技巧 🔥

### 1. 批量处理

创建多个视频：
```bash
for file in *.txt; do
    python generate_subtitles.py --file "$file" "${file%.txt}.srt"
done
```

### 2. 添加背景图片

```bash
ffmpeg -loop 1 -i background.jpg -i audio.mp3 \
  -vf "subtitles=subtitles.srt" \
  -c:v libx264 -c:a aac -shortest \
  output.mp4
```

### 3. 视频转 GIF

```bash
ffmpeg -i video.mp4 -vf "fps=10,scale=480:-1" output.gif
```

### 4. 提取音频

```bash
ffmpeg -i video.mp4 -vn -c:a copy audio.aac
```

## 性能优化 ⚡

### 快速预览（低质量）

```bash
ffmpeg ... -preset ultrafast -crf 28 preview.mp4
```

### 高质量输出（慢速）

```bash
ffmpeg ... -preset slow -crf 18 high_quality.mp4
```

### 平衡模式（推荐）

```bash
ffmpeg ... -preset medium -crf 23 balanced.mp4
```

## API 使用限制 📊

MiniMax API 可能有以下限制：
- 单次文本长度限制
- 每分钟调用次数限制
- 每日配额限制

建议：
- 长文本分段处理
- 合理控制调用频率
- 定期检查 API 使用情况

## 文件管理 🗂️

### 默认输出目录

```
/Users/limbo/Downloads/minimax_output/
├── audio_*.mp3        # 音频文件
├── subtitles_*.srt    # 字幕文件
└── video_*.mp4        # 视频文件
```

### 清理临时文件

```bash
# 删除所有临时音频文件
rm /Users/limbo/Downloads/minimax_output/audio_*.mp3

# 删除所有字幕文件
rm /Users/limbo/Downloads/minimax_output/subtitles_*.srt
```

## 版权说明 ©️

- 生成的语音和视频版权归属请参考 MiniMax 使用条款
- 商业使用前请确认相关权限
- 本 Skill 仅供学习和个人使用

## 贡献和反馈 💬

如有问题或建议，请：
1. 检查本 README 和 examples.md
2. 查看 SKILL.md 中的详细说明
3. 向 Claude 描述你遇到的具体问题

## 更新日志 📝

### v1.0.0 (2025-11-19)
- ✨ 初始版本发布
- 🎙️ 支持 MiniMax TTS
- 📝 自动字幕生成
- 🎬 视频合成功能
- 🛠️ 字幕生成工具脚本

## 相关资源 🔗

- [MiniMax MCP 文档](https://github.com/MiniMax-AI/MiniMax-MCP)
- [ffmpeg 官方文档](https://ffmpeg.org/documentation.html)
- [SRT 字幕格式规范](https://en.wikipedia.org/wiki/SubRip)
- [Claude Code 文档](https://docs.claude.com/claude-code)

---

**享受创作的乐趣！** 🎉
