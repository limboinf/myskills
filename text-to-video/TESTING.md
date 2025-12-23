# 文本转视频 Skill 测试指南

## 环境验证 ✅

在开始测试前，确保以下条件已满足：

### 1. 检查 MiniMax MCP 配置

```bash
# 查看配置文件
cat ~/.claude/claude_desktop_config.json
```

确认包含以下内容：
```json
{
  "mcpServers": {
    "MiniMax": {
      "command": "uvx",
      "args": ["minimax-mcp", "-y"],
      "env": {
        "MINIMAX_API_KEY": "your-actual-api-key",
        "MINIMAX_MCP_BASE_PATH": "/Users/limbo/Downloads/minimax_output",
        "MINIMAX_API_HOST": "https://api.minimaxi.com"
      }
    }
  }
}
```

### 2. 检查 ffmpeg 安装

```bash
# 检查 ffmpeg 是否安装
which ffmpeg
ffmpeg -version
```

预期输出应包含版本信息（如：`ffmpeg version 7.1.1`）

### 3. 检查输出目录

```bash
# 确认输出目录存在
ls -la /Users/limbo/Downloads/minimax_output
```

如果不存在，创建它：
```bash
mkdir -p /Users/limbo/Downloads/minimax_output
```

### 4. 重启 Claude Desktop

**重要**：配置文件修改后必须重启 Claude Desktop 才能生效。

---

## 测试步骤 🧪

### 测试 1：字幕生成脚本

**目的**：验证字幕生成功能是否正常

**步骤**：

1. 创建测试文本文件：
```bash
cat > /Users/limbo/Downloads/test_text.txt << 'EOF'
欢迎来到今天的新闻播报。今天的主要新闻是人工智能技术取得重大突破。研究人员开发出了新一代的语音合成系统，能够生成更加自然流畅的语音。这项技术将广泛应用于教育、娱乐和商业领域。感谢收看，我们下期再见。
EOF
```

2. 运行字幕生成脚本：
```bash
python3 ~/.claude/skills/text-to-video/scripts/generate_subtitles.py \
  --file /Users/limbo/Downloads/test_text.txt \
  /Users/limbo/Downloads/minimax_output/test_subtitles.srt
```

3. 验证输出：
```bash
cat /Users/limbo/Downloads/minimax_output/test_subtitles.srt
```

**预期结果**：
- ✅ 输出 "✓ 共分割为 X 个句子"
- ✅ 生成 SRT 文件
- ✅ 文件包含正确的时间戳和文本

**实际结果示例**：
```
✓ 共分割为 5 个句子
✓ 字幕文件已保存到: /Users/limbo/Downloads/minimax_output/test_subtitles.srt
✓ 预估总时长: 18.2 秒
```

---

### 测试 2：MCP 工具可用性

**目的**：确认 MiniMax MCP 服务器已正确配置并可用

**在 Claude Code 中执行**：

```
请列出所有可用的 MCP 工具
```

**预期结果**：
- ✅ 看到 `mcp__minimax__text_to_audio` 工具
- ✅ 看到 `mcp__minimax__list_voices` 工具
- ✅ 看到其他 MiniMax 相关工具

---

### 测试 3：语音列表获取

**目的**：验证能否获取 MiniMax 的语音列表

**在 Claude Code 中执行**：

```
使用 MiniMax MCP，列出所有可用的语音选项
```

**预期结果**：
- ✅ 返回语音列表
- ✅ 每个语音包含 ID 和描述
- ✅ 没有 API 错误

---

### 测试 4：完整流程测试（简单）

**目的**：端到端测试完整的文本转视频流程

**在 Claude Code 中执行**：

```
请帮我创建一个简单的测试视频，文本内容是：
"这是一个测试视频。感谢观看。"
```

**Claude 应该执行的步骤**：
1. 列出可用语音
2. 让你选择语音（或使用默认）
3. 调用 `mcp__minimax__text_to_audio` 生成音频
4. 生成 SRT 字幕文件
5. 使用 ffmpeg 合成视频
6. 返回视频文件路径

**预期结果**：
- ✅ 成功生成音频文件（.mp3）
- ✅ 成功生成字幕文件（.srt）
- ✅ 成功生成视频文件（.mp4）
- ✅ 视频可以正常播放
- ✅ 字幕与语音同步

**验证方法**：
```bash
# 检查生成的文件
ls -lh /Users/limbo/Downloads/minimax_output/

# 使用视频播放器打开
open /Users/limbo/Downloads/minimax_output/video_*.mp4
```

---

### 测试 5：自定义样式测试

**目的**：测试自定义背景和字幕样式

**在 Claude Code 中执行**：

```
创建一个视频，使用蓝色背景，白色大号字幕，文本是：
"欢迎来到技术频道。今天我们学习人工智能。"
```

**预期结果**：
- ✅ 视频背景为蓝色
- ✅ 字幕为白色大号字体
- ✅ 视频质量良好

---

### 测试 6：长文本处理

**目的**：测试较长文本的处理能力

**准备测试文本**：
```bash
cat > /Users/limbo/Downloads/long_test.txt << 'EOF'
各位观众大家好，欢迎收看今天的科技新闻。
首先，我们来关注人工智能领域的最新进展。
研究人员最近开发出了一种全新的语音合成技术。
这项技术能够生成更加自然、流畅的人声。
与传统的文本转语音系统相比，新技术在情感表达、韵律控制等方面都有显著提升。
专家表示，这项技术将在教育、娱乐、客服等多个领域发挥重要作用。
接下来，我们来看看这项技术的具体应用场景。
在教育领域，它可以帮助生成有声教材，让学习更加生动有趣。
在娱乐领域，可以为动画、游戏等创造逼真的角色配音。
在客服领域，能够提供更加人性化的自动语音服务。
业内人士认为，随着技术的不断成熟，人工智能语音合成将变得更加普及。
感谢收看今天的新闻，我们下期再见。
EOF
```

**在 Claude Code 中执行**：

```
请将文件 /Users/limbo/Downloads/long_test.txt 的内容转为视频
```

**预期结果**：
- ✅ 正确处理长文本
- ✅ 字幕分句合理
- ✅ 音频时长正确
- ✅ 视频完整无错误

---

## 常见问题排查 🔧

### 问题 1：MCP 工具不可用

**症状**：
```
Error: mcp__minimax__text_to_audio tool not found
```

**排查步骤**：

1. 检查配置文件：
```bash
cat ~/.claude/claude_desktop_config.json
```

2. 确认 API Key 已填写且正确

3. 重启 Claude Desktop

4. 检查 MCP 服务器日志（如果有）

5. 验证网络连接

**解决方案**：
- 确保配置文件格式正确（JSON 格式）
- 确保 MINIMAX_API_KEY 不是 "YOUR_MINIMAX_API_KEY_HERE"
- 重启 Claude Desktop 应用

---

### 问题 2：ffmpeg 命令失败

**症状**：
```
ffmpeg: command not found
```

**解决方案**：
```bash
# macOS
brew install ffmpeg

# 验证安装
ffmpeg -version
```

---

### 问题 3：字幕显示乱码

**症状**：
视频中的中文字幕显示为乱码或方框

**排查步骤**：

1. 检查字幕文件编码：
```bash
file /Users/limbo/Downloads/minimax_output/test_subtitles.srt
```

2. 如果不是 UTF-8，转换编码：
```bash
iconv -f GBK -t UTF-8 input.srt > output.srt
```

**解决方案**：
- 确保字幕文件使用 UTF-8 编码
- 在 Python 脚本中使用 `encoding='utf-8'` 参数

---

### 问题 4：音视频不同步

**症状**：
字幕显示时间与语音不匹配

**排查步骤**：

1. 获取实际音频时长：
```bash
ffprobe -i audio.mp3 -show_entries format=duration -v quiet -of csv="p=0"
```

2. 对比字幕文件的总时长

**解决方案**：
- 使用 `--speed` 参数调整字幕生成速度
- 手动修改 SRT 文件的时间戳

---

### 问题 5：API 调用失败

**症状**：
```
Error: API request failed with status 401
```

**排查步骤**：

1. 验证 API Key 是否有效

2. 检查 API 配额是否用完

3. 确认 API Host 地址正确：
   - 全球：`https://api.minimax.io`
   - 中国大陆：`https://api.minimaxi.com`

**解决方案**：
- 更新有效的 API Key
- 检查账户余额
- 切换正确的 API Host

---

### 问题 6：视频文件过大

**症状**：
生成的视频文件体积很大

**解决方案**：

1. 降低分辨率：
```bash
# 使用 720p 代替 1080p
-s 1280x720
```

2. 调整 CRF 值（质量）：
```bash
# CRF 值越大，文件越小（18-28 推荐）
-crf 26
```

3. 使用更快的编码预设：
```bash
# faster 预设
-preset faster
```

---

## 性能基准 📊

### 预期性能指标

| 指标 | 预期值 | 说明 |
|------|--------|------|
| 字幕生成 | <1 秒 | 500 字以内文本 |
| 音频生成 | 5-10 秒 | 取决于 API 响应 |
| 视频合成 | 3-5 秒 | 1 分钟视频，1080p |
| 总流程时间 | 10-20 秒 | 简单短视频 |

### 文件大小参考

| 时长 | 分辨率 | 预期大小 |
|------|--------|---------|
| 1 分钟 | 1080p | ~5-10 MB |
| 1 分钟 | 720p | ~3-6 MB |
| 5 分钟 | 1080p | ~25-50 MB |

---

## 测试检查清单 ✓

### 配置检查
- [ ] MiniMax MCP 配置文件存在
- [ ] API Key 已正确填写
- [ ] 输出目录已创建
- [ ] ffmpeg 已安装
- [ ] Claude Desktop 已重启

### 功能测试
- [ ] 字幕生成脚本运行成功
- [ ] MCP 工具列表可见
- [ ] 语音列表获取成功
- [ ] 简单文本转视频成功
- [ ] 自定义样式生效
- [ ] 长文本处理成功

### 输出验证
- [ ] 音频文件可播放
- [ ] 字幕文件格式正确
- [ ] 视频文件可播放
- [ ] 字幕与语音同步
- [ ] 视频质量良好

---

## 下一步 🚀

测试通过后，你可以：

1. **创建自己的视频**
   ```
   在 Claude Code 中描述你的需求
   ```

2. **探索高级功能**
   - 查看 `examples.md` 了解更多示例
   - 尝试自定义背景和样式
   - 批量处理多个文本

3. **优化工作流**
   - 保存常用的 ffmpeg 命令
   - 创建自己的模板
   - 自动化重复任务

4. **分享和贡献**
   - 分享你的使用经验
   - 提出改进建议
   - 贡献新的示例

---

**祝测试顺利！** 🎉
