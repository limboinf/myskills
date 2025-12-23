#!/usr/bin/env python3
"""
文本转字幕工具
自动将文本转换为 SRT 格式字幕文件

使用方法：
    python generate_subtitles.py "你的文本内容" output.srt
    python generate_subtitles.py --file input.txt output.srt
"""

import re
import sys
import argparse
from typing import List, Tuple
from datetime import timedelta


def split_sentences(text: str, max_length: int = 50) -> List[str]:
    """
    将文本分割为句子

    Args:
        text: 输入文本
        max_length: 单句最大长度（字符数）

    Returns:
        句子列表
    """
    # 按标点符号分句
    sentences = re.split(r'([。！？.!?])', text)

    # 重新组合句子和标点
    result = []
    for i in range(0, len(sentences) - 1, 2):
        sentence = sentences[i] + (sentences[i + 1] if i + 1 < len(sentences) else '')
        sentence = sentence.strip()
        if sentence:
            # 如果句子过长，在逗号处分割
            if len(sentence) > max_length:
                parts = re.split(r'([,，;；])', sentence)
                temp = ""
                for j in range(0, len(parts) - 1, 2):
                    part = parts[j] + (parts[j + 1] if j + 1 < len(parts) else '')
                    if len(temp + part) <= max_length:
                        temp += part
                    else:
                        if temp:
                            result.append(temp.strip())
                        temp = part
                if temp:
                    result.append(temp.strip())
            else:
                result.append(sentence)

    return [s for s in result if s]


def estimate_duration(text: str, speed: float = 5.0) -> float:
    """
    估算文本朗读时长

    Args:
        text: 文本内容
        speed: 朗读速度（字/秒），默认 5 字/秒

    Returns:
        预估时长（秒）
    """
    # 统计中文字符
    chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
    # 统计英文单词
    english_words = len(re.findall(r'\b[a-zA-Z]+\b', text))

    # 中文按字数计算，英文按单词数计算（3词/秒）
    duration = chinese_chars / speed + english_words / 3.0

    # 最少 2 秒
    return max(2.0, duration)


def format_timestamp(seconds: float) -> str:
    """
    将秒数转换为 SRT 时间戳格式

    Args:
        seconds: 秒数

    Returns:
        SRT 格式时间戳 (HH:MM:SS,mmm)
    """
    td = timedelta(seconds=seconds)
    hours = int(td.total_seconds() // 3600)
    minutes = int((td.total_seconds() % 3600) // 60)
    secs = int(td.total_seconds() % 60)
    millis = int((td.total_seconds() % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def generate_srt(sentences: List[str], speed: float = 5.0) -> str:
    """
    生成 SRT 格式字幕内容

    Args:
        sentences: 句子列表
        speed: 朗读速度（字/秒）

    Returns:
        SRT 格式字幕内容
    """
    srt_content = []
    current_time = 0.0

    for i, sentence in enumerate(sentences, 1):
        # 计算当前句子的时长
        duration = estimate_duration(sentence, speed)

        # 生成时间戳
        start_time = format_timestamp(current_time)
        end_time = format_timestamp(current_time + duration)

        # 添加字幕条目
        srt_content.append(f"{i}")
        srt_content.append(f"{start_time} --> {end_time}")
        srt_content.append(sentence)
        srt_content.append("")  # 空行

        # 更新时间
        current_time += duration

    return "\n".join(srt_content)


def main():
    parser = argparse.ArgumentParser(
        description='将文本转换为 SRT 格式字幕文件',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s "欢迎来到今天的新闻播报。" output.srt
  %(prog)s --file input.txt output.srt
  %(prog)s --file input.txt output.srt --speed 6
        """
    )

    parser.add_argument(
        'text',
        nargs='?',
        help='要转换的文本内容（如果不使用 --file）'
    )

    parser.add_argument(
        'output',
        help='输出的 SRT 文件路径'
    )

    parser.add_argument(
        '--file', '-f',
        help='从文件读取文本内容'
    )

    parser.add_argument(
        '--speed', '-s',
        type=float,
        default=5.0,
        help='朗读速度（字/秒），默认 5.0'
    )

    parser.add_argument(
        '--max-length', '-m',
        type=int,
        default=50,
        help='单句最大长度，默认 50'
    )

    args = parser.parse_args()

    # 获取文本内容
    if args.file:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            print(f"错误：无法读取文件 {args.file}: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.text:
        text = args.text
    else:
        parser.print_help()
        sys.exit(1)

    # 处理文本
    text = text.strip()
    if not text:
        print("错误：文本内容为空", file=sys.stderr)
        sys.exit(1)

    # 分句
    sentences = split_sentences(text, args.max_length)

    if not sentences:
        print("错误：无法分割句子", file=sys.stderr)
        sys.exit(1)

    print(f"✓ 共分割为 {len(sentences)} 个句子")

    # 生成 SRT
    srt_content = generate_srt(sentences, args.speed)

    # 写入文件
    try:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(srt_content)
        print(f"✓ 字幕文件已保存到: {args.output}")

        # 计算总时长
        total_duration = sum(estimate_duration(s, args.speed) for s in sentences)
        print(f"✓ 预估总时长: {total_duration:.1f} 秒")

    except Exception as e:
        print(f"错误：无法写入文件 {args.output}: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
