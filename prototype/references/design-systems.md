# 设计系统参考指南

本文档概述了主要的设计系统及其核心特征，帮助您为原型设计选择合适的设计语言。

## 微信工作风格 (WeChat Work Style)

### 核心特征

- **品牌色**: 科技蓝 `#3478F6`
- **圆角**: 8px
- **按钮高度**: 44px
- **字体**: PingFang SC (苹方)
- **设计理念**: 企业级、专业、高效

### 颜色系统

```css
--primary: #3478F6;        /* 主色 */
--primary-hover: #2A63D6;  /* 悬停 */
--success: #07C160;        /* 成功 */
--warning: #FF9700;        /* 警告 */
--danger: #FA5151;         /* 危险 */
--text-primary: #1A1A1A;   /* 主要文字 */
--text-secondary: #7F7F7F; /* 次要文字 */
--border: #E5E5E5;         /* 边框 */
--bg: #F8F8F8;             /* 背景 */
```

### 组件规范

- **按钮**: 44px 高度，8px 圆角，主色填充
- **输入框**: 44px 高度，1px 边框，8px 圆角
- **卡片**: 12px 圆角，白色背景，轻微阴影
- **间距**: 8px 基础单位，常见 16px、24px、32px

### 交互特点

- 点击反馈明显
- 转场动画简洁
- 强调即时通讯场景优化

---

## iOS 原生风格 (iOS Native Style)

### 核心特征

- **品牌色**: 系统蓝 `#007AFF`
- **圆角**: 10px、13.5px、16px (不同层级)
- **字体**: San Francisco (SF Pro)
- **设计理念**: 极简、清晰、层次分明

### 颜色系统

```css
--system-blue: #007AFF;      /* 系统蓝 */
--system-green: #34C759;     /* 系统绿 */
--system-orange: #FF9500;    /* 系统橙 */
--system-red: #FF3B30;       /* 系统红 */
--system-gray: #8E8E93;      /* 系统灰 */
--label-primary: #000000;    /* 主要标签 */
--label-secondary: #8E8E93;  /* 次要标签 */
--background: #FFFFFF;       /* 背景 */
--grouped-bg: #F2F2F7;       /* 分组背景 */
```

### 组件规范

- **导航栏**: 半透明，毛玻璃效果
- **按钮**: 10px 圆角，高度 34px (小) / 44px (大)
- **表单**: 分组样式，右侧箭头指示
- **列表**: 分组圆角卡片，标准高度 44px

### 交互特点

- 优雅的转场动画
- 3D Touch/Haptic Feedback
- 模态视图从底部滑入
- 强调手势操作

---

## Material Design (Material 3)

### 核心特征

- **品牌色**: 自定义 (常用 `#6200EE` 或 `#03DAC6`)
- **圆角**: 4px、8px、12px、16px (可变圆角)
- **字体**: Roboto
- **设计理念**: 大胆、色彩丰富、动效引导

### 颜色系统

```css
--md-primary: #6200EE;           /* 主色 */
--md-primary-container: #D0BCFF; /* 主色容器 */
--md-secondary: #03DAC6;         /* 次要色 */
--md-surface: #FFFFFF;           /* 表面 */
--md-on-primary: #FFFFFF;        /* 主色上文字 */
--md-on-surface: #1C1B1F;        /* 表面上文字 */
```

### 组件规范

- **按钮**:
  - FAB (浮动操作按钮): 56px 圆形
  - 悬挂按钮: 4px 圆角
  - 文本按钮: 0px 圆角
- **卡片**: 12px 圆角，可选高度 (1dp-8dp)
- **输入框**: 浮动标签，2px 底部线条
- **导航**: 侧边抽屉，底部导航栏

### 交互特点

- 波纹点击反馈 (Ripple Effect)
- 阴影层级 (Elevation 0-24dp)
- 强调动效和过渡
- 自适应布局

---

## Ant Design Mobile (蚂蚁移动端)

### 核心特征

- **品牌色**: 蚂蚁蓝 `#108EE9`
- **圆角**: 5px (基础)、8px、12px
- **字体**: PingFang SC / San Francisco
- **设计理念**: 企业级、表单友好、一致性

### 颜色系统

```css
--primary: #108EE9;          /* 主色 */
--primary-tap: #0E80D2;      /* 点击 */
--success: #07C160;          /* 成功 */
--warning: #FF9700;          /* 警告 */
--danger: #FF4D4F;           /* 危险 */
--grey-1: #F7F8FA;           /* 灰阶1 */
--grey-2: #F5F5F5;           /* 灰阶2 */
--grey-3: #E8E8E8;           /* 灰阶3 */
```

### 组件规范

- **按钮**:
  - 大按钮: 44px 高度，5px 圆角
  - 小按钮: 32px 高度，4px 圆角
- **输入框**: 44px 高度，1px 边框，5px 圆角
- **卡片**: 8px 圆角，白色背景
- **间距**: 15px 基础单位，常见 8px、12px、15px、20px、30px

### 交互特点

- 点击态反馈明显 (tap-highlight)
- 表单验证即时反馈
- 弹窗和提示标准化
- 强调移动端表单体验

---

## 设计系统选择指南

### 选择微信工作风格如果

- ✅ 企业内部工具/CRM/ERP
- ✅ 需要与微信生态集成
- ✅ 用户主要是中国商务人群
- ✅ 强调效率和专业感

### 选择 iOS 原生风格如果

- ✅ 纯 iOS 应用，不考虑 Android
- ✅ 追求极致的原生体验
- ✅ 内容消费型应用
- ✅ 高端用户群体

### 选择 Material Design 如果

- ✅ 跨平台应用 (Android/iOS/Web)
- ✅ 需要丰富的动效展示
- ✅ 创新型/年轻化产品
- ✅ Google 生态集成

### 选择 Ant Design Mobile 如果

- ✅ 企业级移动应用
- ✅ 复杂表单场景
- ✅ 需要快速开发和一致性
- ✅ 中后台管理系统移动端

---

## 快速参考表

| 特性 | 微信工作 | iOS 原生 | Material | Ant Design |
|------|----------|----------|----------|------------|
| 主色 | #3478F6 | #007AFF | #6200EE | #108EE9 |
| 圆角 | 8px | 10px | 4-16px | 5px |
| 按钮高度 | 44px | 44px | 36-56px | 44px |
| 基础字体 | PingFang | SF Pro | Roboto | PingFang |
| 适用场景 | 企业工具 | 原生体验 | 跨平台创新 | 企业表单 |
| 开发速度 | 中等 | 慢 | 中等 | 快 |

---

## 原型设计建议

### 通用原则

1. **保持一致性**: 选择一个系统后，全站统一使用
2. **适度调整**: 可以微调颜色和间距，但保持核心特征
3. **响应式**: 确保在不同屏幕尺寸下的可用性
4. **可访问性**: 确保颜色对比度符合 WCAG 标准

### 推荐工具

- **Figma**: 使用组件库和样式变量
- **Sketch**: 符号库和共享样式
- **Adobe XD**: 组件状态和重复网格
- **即时设计**: 国内协作友好

### 检查清单

- [ ] 颜色系统完整 (主色、辅助色、状态色、中性色)
- [ ] 字体层级清晰 (H1-H6、正文、辅助文字)
- [ ] 间距系统统一 (4px 或 8px 基准)
- [ ] 组件状态完整 (默认、悬停、点击、禁用、加载)
- [ ] 交互反馈明确 (点击、成功、错误、空状态)

---

## 参考资源

- **微信工作**: [微信官方设计指南](https://work.weixin.qq.com/)
- **iOS**: [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- **Material**: [Material Design 3](https://m3.material.io/)
- **Ant Design**: [Ant Design Mobile](https://mobile.ant.design/)

---

*本文件用于指导原型设计时的设计系统选择，可根据具体项目需求进行调整。*
