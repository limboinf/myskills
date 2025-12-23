# Prototype Skill 使用示例

## 示例 1：播客应用（类似小宇宙）

### 用户输入
```
/prototype 开发一个类似小宇宙的播客应用，需要iOS深色模式风格
```

### Claude 需求评估

我来帮你创建播客应用的高保真原型。首先确认几个关键信息：

**已识别信息：**
- 产品类型：播客应用（参考：小宇宙）
- 目标平台：iOS
- 设计风格：深色模式

**需要补充：**
1. 核心功能是否包含以下内容？
   - 首页推荐
   - 播客发现/搜索
   - 订阅管理
   - 播放器
   - 个人中心
   - 设置

2. 是否需要以下特殊功能？
   - 播客剧集列表
   - 评论/互动
   - 下载离线
   - 播放历史
   - 睡眠定时

### 用户确认
```
功能都要，再加上播放历史和睡眠定时
```

### Claude UX 分析

```markdown
## UX 分析报告

### 产品定位
一款专注于中文播客内容的高品质收听应用，提供沉浸式的音频体验。

### 目标用户
- 25-40岁职场人群
- 通勤/运动/睡前场景
- 追求优质内容和良好体验

### 核心功能
1. 首页推荐 - 个性化内容推荐
2. 发现 - 分类浏览和搜索
3. 订阅 - 管理订阅的播客
4. 播放器 - 核心播放控制
5. 我的 - 个人中心和设置

### 用户流程
发现播客 → 订阅 → 收听剧集 → 互动/收藏

### 交互逻辑
- 底部 Tab 导航（5个标签）
- 迷你播放器常驻底部
- 下拉刷新/上拉加载
- 滑动操作（删除/收藏）
```

### Claude 界面规划

```markdown
## 界面规划

### 页面清单（8个页面）
1. index.html - 主入口（iframe 展示所有页面）
2. home.html - 首页（推荐内容）
3. discover.html - 发现页（分类+搜索）
4. subscriptions.html - 订阅列表
5. player.html - 全屏播放器
6. podcast-detail.html - 播客详情页
7. profile.html - 个人中心
8. settings.html - 设置（含睡眠定时）

### Tab Bar 结构
- 首页（fa-home）
- 发现（fa-compass）
- 订阅（fa-bookmark）
- 我的（fa-user）

### 设计要素
- 深色主题 (#121212 背景)
- 强调色：#1DB954（参考 Spotify 绿）
- 圆角卡片设计
- 毛玻璃效果状态栏
```

### Gemini CLI 调用示例

```bash
# 1. 创建目录
mkdir -p ./prototype

# 2. 生成首页
cd ./prototype && gemini --model gemini-3-flash-preview  --yolo "你是专业的前端开发者。请创建 home.html 文件。

这是一个类似小宇宙的播客应用首页，iOS 深色模式风格。

## 设计规范
- 尺寸：iPhone 15 Pro (393x852px)
- 边框圆角：47px
- 背景色：#121212
- 强调色：#1DB954

## 页面结构
1. iOS 状态栏（47px，白色文字，显示时间和图标）
2. 顶部标题栏（'发现好内容' + 搜索图标）
3. 横向滚动的推荐专题卡片
4. '正在收听' 区域（如果有播放中的内容）
5. '热门推荐' 播客列表（封面+标题+订阅数）
6. '精选剧集' 列表（封面+标题+时长+播放按钮）
7. 迷你播放器（固定在底部导航上方）
8. 底部 Tab Bar（首页/发现/订阅/我的）

## 技术要求
- HTML + Tailwind CSS (CDN)
- FontAwesome 6 图标 (CDN)
- 使用 https://picsum.photos/200 作为封面图
- 可滚动内容区域
- 当前页面首页 Tab 高亮

请直接创建文件。"

# 3. 生成发现页
gemini --model gemini-3-flash-preview  --yolo "创建 discover.html - 播客发现页面..."

# 4. 生成其他页面...
```

---

## 示例 2：电商应用（PC Web 版）

### 用户输入
```
/prototype --pc 电商网站，包含首页、商品列表、商品详情、购物车、结算页面
```

### Claude 界面规划

```markdown
## 界面规划

### 页面清单（6个页面）
1. index.html - 主入口
2. home.html - 首页（Banner + 分类 + 推荐）
3. products.html - 商品列表页
4. product-detail.html - 商品详情页
5. cart.html - 购物车
6. checkout.html - 结算页面

### 导航结构
- 顶部：Logo + 搜索框 + 购物车 + 用户中心
- 分类导航栏
- 侧边筛选（商品列表页）

### PC 布局规范
- 最大宽度：1440px
- 居中显示
- 响应式断点
```

### Gemini CLI 调用

必须命令是：`gemini --model gemini-3-flash-preview --yolo`

```bash
cd ./prototype && gemini --model gemini-3-flash-preview --yolo "创建 home.html - PC 端电商首页

## 设计规范
- 最大宽度：1440px
- 居中显示
- 现代简约风格

## 页面结构
1. 顶部导航栏（Logo + 搜索 + 购物车 + 登录）
2. 分类导航（电子/服装/家居/美妆等）
3. 轮播 Banner（3-4张）
4. 限时秒杀区域
5. 热门分类入口（图标+文字）
6. 推荐商品网格（4列）
7. 页脚（关于/帮助/联系）

请直接创建文件。"
```

---

## 示例 3：社交应用

### 用户输入
```
/prototype 类似即刻的社交应用，需要动态流、话题、个人主页
```

### 页面规划
1. home.html - 动态流首页
2. topic.html - 话题页面
3. topic-detail.html - 话题详情
4. profile.html - 个人主页
5. compose.html - 发布动态
6. notifications.html - 通知中心
7. settings.html - 设置

---

## 示例 4：工具类应用

### 用户输入
```
/prototype 番茄钟应用，专注计时、休息计时、统计功能
```

### 页面规划
1. timer.html - 计时器主页
2. stats.html - 统计页面
3. settings.html - 设置页面
4. history.html - 历史记录

---

## 质量验证检查清单

每个页面生成后，Claude 会验证：

```markdown
### home.html 检查结果

- [x] HTML 语法正确
- [x] Tailwind 类名有效
- [x] FontAwesome 图标显示正常
- [x] 尺寸 393x852px
- [x] 状态栏 47px
- [x] Tab Bar 83px
- [x] 可独立浏览
- [x] 深色主题一致
- [ ] 待检查：图片加载

### 发现的问题
- 第3张推荐卡片图片 404
- 解决：替换为其他 picsum ID
```

---

## 常见提示词模板

### Mobile 首页模板
```
创建 home.html - [应用名]首页

## 设计规范
- iPhone 15 Pro (393x852px)
- 深色/浅色模式
- 圆角 47px

## 页面结构
1. iOS 状态栏
2. 导航栏（标题 + 操作按钮）
3. [具体内容区域]
4. 底部 Tab Bar

## 技术要求
- Tailwind CSS + FontAwesome 6
- picsum.photos 图片
```

### Mobile 列表页模板
```
创建 list.html - [内容类型]列表

## 列表项结构
- 左：封面/头像（圆形/方形）
- 中：标题 + 描述 + 标签
- 右：操作按钮/时间

## 交互
- 下拉刷新指示器
- 加载更多
- 空状态
```

### Mobile 详情页模板
```
创建 detail.html - [内容]详情

## 页面结构
1. 返回导航
2. 主图/封面
3. 标题信息
4. 详细内容
5. 操作栏（收藏/分享/购买）
```
