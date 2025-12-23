# 文本转视频 Skill - 快速开始 🚀

只需 5 分钟，即可开始生成专业的带语音和字幕的视频！

## 第 1 步：安装 ffmpeg （1 分钟）

```bash
# macOS
brew install ffmpeg

# 验证安装
ffmpeg -version
```

## 第 2 步：配置 MiniMax API （2 分钟）

1. **获取 API Key**（如果还没有）：
   - 访问 MiniMax 官网注册账号
   - 获取 API Key

2. **编辑配置文件**：

   配置文件已创建在：`~/.claude/claude_desktop_config.json`

   打开文件，确认 `MINIMAX_API_KEY` 已填写（应该已经填好了）：
   ```json
   {
     "mcpServers": {
       "MiniMax": {
         "command": "uvx",
         "args": ["minimax-mcp", "-y"],
         "env": {
           "MINIMAX_API_KEY": "eyJhbGciOiJS...",
           "MINIMAX_MCP_BASE_PATH": "/Users/limbo/Downloads/minimax_output",
           "MINIMAX_API_HOST": "https://api.minimaxi.com"
         }
       }
     }
   }
   ```

## 第 3 步：重启 Claude Desktop （30 秒）

**重要**：配置修改后必须重启 Claude Desktop！

1. 完全退出 Claude Desktop
2. 重新启动 Claude Desktop

## 第 4 步：测试 Skill （1 分钟）

在 Claude Code 中输入：

```
请帮我创建一个简单的测试视频，文本内容是：
"这是一个测试视频。感谢观看。"
```

Claude 会自动：
1. ✅ 列出可用语音
2. ✅ 生成音频
3. ✅ 创建字幕
4. ✅ 合成视频
5. ✅ 输出文件路径

## 第 5 步：查看结果 （30 秒）

```bash
# 查看生成的文件
ls -lh /Users/limbo/Downloads/minimax_output/

# 播放视频
open /Users/limbo/Downloads/minimax_output/video_*.mp4
```

---

## 恭喜！🎉

你已经成功创建了第一个文本转视频！

## 下一步可以做什么？

### 📚 学习更多示例

查看 `examples.md` 了解：
- 新闻播报视频
- 教程讲解视频
- 产品宣传视频
- 自定义样式
- 长文本处理

### 🛠️ 使用辅助工具

字幕生成脚本可以独立使用：

```bash
# 基本用法
python3 ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  "你的文本" \
  output.srt

# 从文件读取
python3 ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  --file input.txt \
  output.srt
```

### 🎨 自定义视频样式

尝试不同的背景和字幕样式：

```
创建一个视频，使用蓝色背景，白色大号字幕，文本是：
"欢迎来到技术频道"
```

### 📖 查看完整文档

- `README.md` - 完整功能介绍
- `SKILL.md` - 技术细节和工作流程
- `TESTING.md` - 测试指南和问题排查
- `examples.md` - 丰富的使用示例

---

## 常见问题速查 ❓

### Q: MCP 工具不可用？

**A**: 确保：
1. API Key 已正确填写
2. 已重启 Claude Desktop
3. 网络连接正常

### Q: ffmpeg 未安装？

**A**: 运行 `brew install ffmpeg`

### Q: 字幕乱码？

**A**: 字幕文件应使用 UTF-8 编码

### Q: 视频太大？

**A**: 降低分辨率（720p）或调整质量参数（-crf 26）

---

## 快速命令参考 📝

```bash
# 生成字幕
python3 ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  --file input.txt output.srt

# 查看输出目录
ls -lh /Users/limbo/Downloads/minimax_output/

# 播放视频
open /Users/limbo/Downloads/minimax_output/video_*.mp4

# 获取音频时长
ffprobe -i audio.mp3 -show_entries format=duration -v quiet -of csv="p=0"
```

---

## 技术支持 💬

遇到问题？请：
1. 查看 `TESTING.md` 的问题排查部分
2. 查看 `README.md` 的常见问题部分
3. 向 Claude 描述具体问题

---

**开始创作精彩视频吧！** ✨
