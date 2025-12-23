# 文本转视频 Skill 使用示例

## 示例 1：简单新闻播报

### 用户请求
```
帮我创建一个新闻播报视频，内容如下：
"各位观众大家好，欢迎收看今日新闻。今天的头条新闻是人工智能技术取得重大突破。研究人员开发出了新一代的语音合成系统，能够生成更加自然流畅的语音。这项技术将广泛应用于教育、娱乐和商业领域。感谢收看，我们下期再见。"
```

### 执行步骤

1. **列出可用语音**
```
使用 MCP 工具：mcp__minimax__list_voices
```

2. **选择语音**
```
从列表中选择适合新闻播报的专业语音，例如：
- Voice ID: professional_male_01
- 描述：专业男声，适合新闻播报
```

3. **生成音频**
```
使用 MCP 工具：mcp__minimax__text_to_audio
参数：
- text: "各位观众大家好，欢迎收看今日新闻..."
- voice: professional_male_01
- output_file: /Users/limbo/Downloads/minimax_output/news_audio.mp3
```

4. **创建字幕文件**
```srt
1
00:00:00,000 --> 00:00:03,000
各位观众大家好，欢迎收看今日新闻。

2
00:00:03,000 --> 00:00:07,000
今天的头条新闻是人工智能技术取得重大突破。

3
00:00:07,000 --> 00:00:11,000
研究人员开发出了新一代的语音合成系统，

4
00:00:11,000 --> 00:00:14,000
能够生成更加自然流畅的语音。

5
00:00:14,000 --> 00:00:18,000
这项技术将广泛应用于教育、娱乐和商业领域。

6
00:00:18,000 --> 00:00:21,000
感谢收看，我们下期再见。
```

5. **合成视频**
```bash
ffmpeg -f lavfi -i color=c=black:s=1920x1080:d=21 \
  -i /Users/limbo/Downloads/minimax_output/news_audio.mp3 \
  -vf "subtitles=/Users/limbo/Downloads/minimax_output/news_subtitles.srt:force_style='Fontsize=48,PrimaryColour=&HFFFFFF,Alignment=2'" \
  -c:v libx264 -c:a aac -shortest \
  /Users/limbo/Downloads/minimax_output/news_video.mp4
```

### 预期输出
```
✅ 视频生成成功！
📁 输出路径：/Users/limbo/Downloads/minimax_output/news_video.mp4
⏱️ 视频时长：约 21 秒
📐 分辨率：1920x1080
```

---

## 示例 2：教程讲解视频

### 用户请求
```
生成一个编程教程视频：
"大家好，今天我们来学习 Python 的基础语法。首先，我们来了解变量的概念。变量就像一个容器，可以存储数据。在 Python 中，我们可以使用等号来给变量赋值。例如，x 等于 10，这样我们就创建了一个名为 x 的变量，它的值是 10。接下来，我们会学习更多的数据类型。"
```

### 执行步骤

1. **选择合适的语音**
```
选择友好、清晰的教学语音：
- Voice ID: teacher_female_01
- 描述：温和女声，适合教学
```

2. **文本分句**
```
1. "大家好，今天我们来学习 Python 的基础语法。"
2. "首先，我们来了解变量的概念。"
3. "变量就像一个容器，可以存储数据。"
4. "在 Python 中，我们可以使用等号来给变量赋值。"
5. "例如，x 等于 10，"
6. "这样我们就创建了一个名为 x 的变量，它的值是 10。"
7. "接下来，我们会学习更多的数据类型。"
```

3. **生成字幕（带代码高亮样式）**
```srt
1
00:00:00,000 --> 00:00:04,000
大家好，今天我们来学习 Python 的基础语法。

2
00:00:04,000 --> 00:00:07,000
首先，我们来了解变量的概念。

3
00:00:07,000 --> 00:00:10,000
变量就像一个容器，可以存储数据。

4
00:00:10,000 --> 00:00:14,000
在 Python 中，我们可以使用等号来给变量赋值。

5
00:00:14,000 --> 00:00:16,000
例如，x = 10，

6
00:00:16,000 --> 00:00:20,000
这样我们就创建了一个名为 x 的变量，它的值是 10。

7
00:00:20,000 --> 00:00:24,000
接下来，我们会学习更多的数据类型。
```

4. **自定义视频样式（蓝色背景）**
```bash
ffmpeg -f lavfi -i color=c=#1e3a8a:s=1920x1080:d=24 \
  -i /Users/limbo/Downloads/minimax_output/tutorial_audio.mp3 \
  -vf "subtitles=/Users/limbo/Downloads/minimax_output/tutorial_subtitles.srt:force_style='Fontsize=52,PrimaryColour=&HFFFFFF,Alignment=5,Bold=1'" \
  -c:v libx264 -c:a aac -shortest \
  /Users/limbo/Downloads/minimax_output/tutorial_video.mp4
```

---

## 示例 3：产品宣传视频

### 用户请求
```
帮我制作一个产品宣传视频：
"全新上市！我们的智能手表不仅时尚美观，更具备强大的健康监测功能。实时心率监测，睡眠质量分析，运动轨迹记录。让科技守护您的健康，让生活更加精彩。立即购买，享受限时优惠！"
```

### 执行步骤

1. **选择活力语音**
```
选择充满活力的宣传语音：
- Voice ID: energetic_female_01
- 描述：活泼女声，适合广告宣传
```

2. **创建动态字幕**
```srt
1
00:00:00,000 --> 00:00:02,000
🎉 全新上市！

2
00:00:02,000 --> 00:00:06,000
我们的智能手表不仅时尚美观，
更具备强大的健康监测功能。

3
00:00:06,000 --> 00:00:10,000
✓ 实时心率监测
✓ 睡眠质量分析
✓ 运动轨迹记录

4
00:00:10,000 --> 00:00:14,000
让科技守护您的健康，让生活更加精彩。

5
00:00:14,000 --> 00:00:17,000
🔥 立即购买，享受限时优惠！
```

3. **渐变背景视频**
```bash
ffmpeg -f lavfi -i "color=c=#667eea:s=1920x1080:d=17,fade=in:0:25" \
  -i /Users/limbo/Downloads/minimax_output/promo_audio.mp3 \
  -vf "subtitles=/Users/limbo/Downloads/minimax_output/promo_subtitles.srt:force_style='Fontsize=56,PrimaryColour=&HFFFFFF,Alignment=5,Bold=1,Shadow=2'" \
  -c:v libx264 -c:a aac -shortest \
  /Users/limbo/Downloads/minimax_output/promo_video.mp4
```

---

## 示例 4：多语言字幕

### 用户请求
```
创建一个中英双语字幕的欢迎视频：
"欢迎来到我们的平台。Welcome to our platform."
```

### 双语字幕文件
```srt
1
00:00:00,000 --> 00:00:03,000
欢迎来到我们的平台
Welcome to our platform
```

### ffmpeg 命令（双行字幕）
```bash
ffmpeg -f lavfi -i color=c=#2d3748:s=1920x1080:d=3 \
  -i /Users/limbo/Downloads/minimax_output/welcome_audio.mp3 \
  -vf "subtitles=/Users/limbo/Downloads/minimax_output/welcome_subtitles.srt:force_style='Fontsize=44,PrimaryColour=&HFFFFFF,Alignment=2'" \
  -c:v libx264 -c:a aac -shortest \
  /Users/limbo/Downloads/minimax_output/welcome_video.mp4
```

---

## 示例 5：长文本分段处理

### 用户请求
```
将这篇 2000 字的文章转为视频（文章内容省略）
```

### 处理策略

1. **文本分段**
```
将长文本分为多个段落：
- 段落1：0-500 字
- 段落2：501-1000 字
- 段落3：1001-1500 字
- 段落4：1501-2000 字
```

2. **分别生成音频**
```
为每个段落生成单独的音频文件：
- segment1_audio.mp3
- segment2_audio.mp3
- segment3_audio.mp3
- segment4_audio.mp3
```

3. **合并音频**
```bash
# 创建文件列表
echo "file 'segment1_audio.mp3'" > audio_list.txt
echo "file 'segment2_audio.mp3'" >> audio_list.txt
echo "file 'segment3_audio.mp3'" >> audio_list.txt
echo "file 'segment4_audio.mp3'" >> audio_list.txt

# 合并音频
ffmpeg -f concat -safe 0 -i audio_list.txt -c copy final_audio.mp3
```

4. **生成完整视频**
```bash
ffmpeg -f lavfi -i color=c=black:s=1920x1080:d=<总时长> \
  -i final_audio.mp3 \
  -vf "subtitles=final_subtitles.srt:force_style='Fontsize=48,PrimaryColour=&HFFFFFF,Alignment=2'" \
  -c:v libx264 -c:a aac -shortest \
  final_video.mp4
```

---

## 高级技巧

### 1. 自定义字体

```bash
# 使用自定义字体（需要指定字体路径）
ffmpeg -f lavfi -i color=c=black:s=1920x1080:d=10 \
  -i audio.mp3 \
  -vf "subtitles=subtitles.srt:force_style='FontName=Arial,Fontsize=48,PrimaryColour=&HFFFFFF'" \
  -c:v libx264 -c:a aac -shortest \
  output.mp4
```

### 2. 添加背景图片

```bash
# 使用图片作为背景
ffmpeg -loop 1 -i background.jpg -i audio.mp3 \
  -vf "subtitles=subtitles.srt:force_style='Fontsize=48,PrimaryColour=&HFFFFFF,Alignment=2'" \
  -c:v libx264 -c:a aac -shortest \
  output.mp4
```

### 3. 字幕动画效果

```bash
# 淡入淡出效果
ffmpeg -f lavfi -i color=c=black:s=1920x1080:d=10 \
  -i audio.mp3 \
  -vf "subtitles=subtitles.srt:force_style='Fontsize=48,PrimaryColour=&HFFFFFF,Fade=100'" \
  -c:v libx264 -c:a aac -shortest \
  output.mp4
```

### 4. 调整视频质量

```bash
# 高质量输出（较大文件）
ffmpeg -f lavfi -i color=c=black:s=1920x1080:d=10 \
  -i audio.mp3 \
  -vf "subtitles=subtitles.srt" \
  -c:v libx264 -preset slow -crf 18 \
  -c:a aac -b:a 192k \
  output.mp4

# 低质量输出（较小文件）
ffmpeg -f lavfi -i color=c=black:s=1280x720:d=10 \
  -i audio.mp3 \
  -vf "subtitles=subtitles.srt" \
  -c:v libx264 -preset fast -crf 28 \
  -c:a aac -b:a 96k \
  output.mp4
```

---

## 常见问题解决

### 问题 1：字幕乱码

**原因**：字幕文件编码不是 UTF-8

**解决**：
```bash
# 转换字幕文件编码
iconv -f GBK -t UTF-8 subtitles.srt > subtitles_utf8.srt
```

### 问题 2：音视频不同步

**原因**：字幕时间计算不准确

**解决**：
```bash
# 使用 ffprobe 获取精确音频时长
ffprobe -i audio.mp3 -show_entries format=duration -v quiet -of csv="p=0"
```

### 问题 3：视频输出过大

**原因**：使用了过高的质量设置

**解决**：
```bash
# 降低分辨率或调整 CRF 值
ffmpeg ... -s 1280x720 -crf 26 ...
```

---

## 快速参考

### 常用 ffmpeg 参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `-f lavfi` | 使用虚拟输入 | `-f lavfi -i color=c=black` |
| `-i` | 输入文件 | `-i audio.mp3` |
| `-vf` | 视频滤镜 | `-vf "subtitles=subs.srt"` |
| `-c:v` | 视频编码器 | `-c:v libx264` |
| `-c:a` | 音频编码器 | `-c:a aac` |
| `-crf` | 质量控制 (18-28) | `-crf 23` |
| `-preset` | 编码速度 | `-preset medium` |
| `-shortest` | 使用最短流的时长 | `-shortest` |

### 字幕样式参数

| 参数 | 说明 | 示例值 |
|------|------|--------|
| `Fontsize` | 字体大小 | `48` |
| `PrimaryColour` | 字体颜色 | `&HFFFFFF` (白色) |
| `Alignment` | 对齐方式 | `2` (顶部居中) |
| `Bold` | 粗体 | `1` (启用) |
| `Shadow` | 阴影 | `2` |
| `Outline` | 边框 | `1` |

### 颜色代码

| 颜色 | 十六进制 |
|------|---------|
| 白色 | `&HFFFFFF` |
| 黑色 | `&H000000` |
| 红色 | `&H0000FF` |
| 绿色 | `&H00FF00` |
| 蓝色 | `&HFF0000` |
| 黄色 | `&H00FFFF` |
