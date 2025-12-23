# 原型设计工具集

一个专注于高保真原型设计的工具集，包含设计系统参考和提示词结构指南。

## 📁 项目结构

```
prototype/
├── README.md                 # 项目说明
├── SKILL.md                  # 技能定义文件（包含完整工作流程）
├── examples.md               # 使用示例
└── references/               # 参考文档
    ├── design-systems.md     # 设计系统对比指南
    └── prompt-structure.md   # 提示词结构参考

# 生成的原型目录（运行时创建）
prototype-{app-name}/
├── DESIGN_NOTES.md           # 设计笔记
├── index.html                # 主入口（iframe容器）
├── home.html                 # 首页
├── [feature].html            # 功能页面
└── assets/                   # 静态资源
```

## 🖼️ 示例展示

![原型设计示例](../assets/prototype-example.png)

## 🎯 核心功能

### 1. 设计系统参考 (`references/design-systems.md`)

包含四大主流设计系统的详细对比：

- **微信工作风格** - 企业级工具首选
- **iOS 原生风格** - 苹果生态应用
- **Material Design** - 跨平台创新产品
- **Ant Design Mobile** - 企业表单场景

每个系统包含：

- 颜色系统 (CSS 变量)
- 组件规范 (按钮、卡片、输入框)
- 交互特点
- 适用场景建议

### 2. 提示词结构指南 (`references/prompt-structure.md`)

完整的原型提示词构建框架：

- **9大核心部分**：角色定义 → 输出格式
- **5步工作流**：从需求收集到优化审查
- **质量检查清单**：确保提示词完整性
- **示例模板**：简单和完整版本

## 🚀 快速开始

### 使用设计系统

```bash
# 查看设计系统对比
cat references/design-systems.md
```

### 构建提示词

```bash
# 查看提示词结构指南
cat references/prompt-structure.md
```

## 📖 使用指南

### 选择设计系统

1. **企业工具** → 微信工作风格 / Ant Design
2. **iOS 专属** → iOS 原生风格
3. **跨平台** → Material Design
4. **快速开发** → Ant Design Mobile

### 创建提示词

1. 参考 `prompt-structure.md` 的 9 部分结构
2. 使用真实内容，避免占位符
3. 指定具体颜色、尺寸、交互
4. 明确输出格式和质量要求

## 🔧 技能调用

这个项目作为 Claude Code 技能使用时，支持以下命令：

- `/prototype` - 生成高保真原型
- `/design-system` - 设计系统咨询
- `/prompt-guide` - 提示词结构指导

### Gemini CLI 集成

**核心特性**：使用 `gemini --model gemini-3-flash-preview --yolo` 自动生成原型代码

```bash
# 生成原型示例
gemini --model gemini-3-flash-preview --yolo "创建一个健康追踪App的首页，使用iOS设计风格，包含今日目标、数据统计和快捷操作"

# 重要参数说明：
# --model gemini-3-flash-preview: 指定使用的模型（必需）
# --yolo: 自动批准所有操作，避免交互等待（必需）
# --sandbox: 在沙箱模式运行（可选，更安全）
```

**工作流程**：

1. 技能生成详细的提示词（包含设计系统规格）
2. 调用 Gemini CLI 执行提示词
3. 生成完整的 HTML/CSS 原型文件
4. 创建 index.html 主入口和设计笔记

## 📋 质量标准

✅ **具体化** - 使用真实数据和尺寸
✅ **一致性** - 全站统一设计系统
✅ **可访问性** - 符合 WCAG 标准
✅ **移动端优先** - 响应式设计
✅ **真实内容** - 避免 Lorem Ipsum

## 🎨 设计原则

- **简单优先** - 不过度设计
- **保持可维护** - 代码清晰易读
- **注重用户体验** - 交互反馈明确
- **跨平台兼容** - 适配多种设备

## 📚 参考资源

- [微信工作设计指南](https://work.weixin.qq.com/)
- [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/)
- [Material Design 3](https://m3.material.io/)
- [Ant Design Mobile](https://mobile.ant.design/)
