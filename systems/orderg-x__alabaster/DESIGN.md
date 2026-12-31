# 素瓷 Alabaster

给消费电子、精密硬件展示、个人效率软件和极简现代官网用的设计系统：大面积纯白留白、素瓷雾灰做材质分层、深炭文字，只有一种精密海蓝留给可以点的东西。安静、通透、像一件打磨很久的硬件。
A high-whitespace system for consumer hardware, product showcases, personal productivity apps and minimal marketing sites: a pure white canvas, porcelain-gray material layers, charcoal type, and a single precise blue reserved for anything interactive.

文件：`tokens.css`（设计变量，含「深空炭灰」深色主题）、`components.css`（组件类，全部取变量）、`components.html`（组件样张）。新设计里先 link `tokens.css`，再 link `components.css`；`<body class="canvas">` 铺上画布色和默认字体。

## 适合做什么 / 别拿它做什么

适合消费电子和精密硬件官网、个人效率软件和极简产品页，包括设备外观预览、偏好设置和型号对照。别用于运行告警墙或高密度工单，雾灰分组不承担紧急程度。

## 三种现成的页面排法

- 壁纸设置。内容限宽 1080px，顶部用 21∶9 预览承接当前选择，下方按 56∶44 分配缩略图与设置。手机预览通栏，三张缩略图保持一排，开关移到下方。
- 偏好面板。单列限 680px，每组 3 至 5 行。设置名称靠左占约三分之二，当前值或开关靠右。手机把长说明移到名称下，整行仍可点。
- 型号比较。左侧四分之一排规格，右侧平分给两到三款设备，先列影响购买的差异。手机只并列两款，规格名横跨一行放在值上面。

## 容易做俗的地方

下文的硬件插画和胶囊按钮仅用于已有组件的结构示例。新产品页优先使用实拍产品图或可操作的界面。海蓝外圈表示已选择，别再叠推荐标签。预览要随裁切方式一起变化。没有实拍设备时直接展示内容，别画机壳、假铰链或高光。

页尾按用途展开组件示例。复制时保留组件结构和状态属性，去掉仅用于静态展示的 `inert`，再接入实际操作。

## 原则

1. **留白就是材质**。一屏九成是白与雾灰。层次靠「白卡放雾灰槽、雾灰卡放白画布」这种材质分层，而不是描边、色块和阴影。区块之间 48–80px，首屏可以更大。
2. **只有一种颜色会说话**。精密海蓝 `#0066CC` 只用在可交互的东西上：主按钮、链接、选中、开关、进度。标题不上色，背景不铺渐变，装饰不用海蓝。
3. **大字收紧，小字放松**。标题 600 / 700 字重、字距 -0.025em，正文 17px、行高 1.75。数字一律等宽，大数字字距再收到 -0.035em。
4. **圆角按层级走**。控件 10px、卡片 18px、展示台和亮点卡 28px；按钮要么全胶囊（营销页），要么 10px 规整圆角（工具软件），同一个界面只选一种。
5. **只有浮起来的东西才有影子**。阴影是多层弥散、透明度不超过 16%；雾面（72% 半透明 + 16px 模糊）只给贴顶导航、轻提示和浮动工具条。

## 颜色

| 角色 | 变量 | 浅色 | 深空炭灰 | 用在哪 · 对比度 |
| --- | --- | --- | --- | --- |
| 画布 | `--color-bg` | `#FFFFFF` | `#111113` | 整页底色；深炭字 16.8:1，深色下雾白字 17.3:1 |
| 素瓷雾灰 · 表面 | `--color-surface` | `#F5F5F7` | `#1C1C1F` | 卡片、展示台、分组清单的槽；深炭字 15.5:1 |
| 次表面 | `--color-surface-2` | `#EAEAEF` | `#2A2A2F` | 分段控件槽、表头、次要按钮；深炭字 14.0:1 |
| 浮起 | `--color-elevated` | `#FFFFFF` | `#232327` | 槽里的白卡、弹窗、菜单；深色下亮一档表达高度 |
| 深炭 · 主文字 | `--color-text` | `#1D1D1F` | `#F5F5F7` | 标题、正文、深色亮点卡 |
| 次文字 | `--color-muted` | `#5E5E66` | `#A1A1AA` | 说明、单位、组标题；对 bg 6.4:1、对 surface 5.9:1、对 surface-2 5.4:1（深色 7.4 / 6.6 / 5.6） |
| 第三级 | `--color-subtle` | `#86868E` | `#75757F` | 占位字、禁用、图标；对 bg 3.6:1，不排正文 |
| 发丝线 | `--color-line` | `#E3E3E8` | `#2E2E33` | 行间分隔、卡片描边 |
| 控件边 | `--color-line-strong` | `#A4A4AC` | `#5C5C64` | 输入框、复选框；对 bg 2.5:1，聚焦后换海蓝 |
| 精密海蓝 · 主色 | `--color-primary` | `#0066CC` | `#1F6FD6` | 主按钮、开关、选中；白字 5.6:1（深色 4.9:1） |
| 海蓝悬停 | `--color-primary-hover` | `#004FA3` | `#185FBF` | 悬停、按下；白字 7.9:1 |
| 海蓝浅底 | `--color-primary-soft` | `#EAF3FC` | `#132A44` | 推荐列、选中行、信息提示；海蓝字 5.0:1（深色 5.2:1） |
| 海蓝文字 | `--color-primary-text` | `#0066CC` | `#4C9EF7` | 链接、文字按钮；对 bg 5.6:1（深色 6.8:1） |
| 苔绿 · 成功 | `--color-success` / `-soft` | `#1E7B3E` / `#E9F5EC` | `#5FC47E` / `#15291C` | 已完成、已连接；对白 5.3:1，浅底上 4.7:1 |
| 琥珀 · 提醒 | `--color-warning` / `-soft` | `#8C5A00` / `#FCF3E1` | `#E5A846` / `#2E2412` | 待处理、电量低；对白 5.9:1，浅底上 5.3:1；点和电量条用 `--color-warning-fill` |
| 珊瑚红 · 错误 | `--color-danger` / `-soft` | `#C4262E` / `#FCEBEC` | `#FF7A72` / `#3A1A1A` | 出错、抹掉、移除；对白 5.7:1，实心底白字 5.7:1 |
| 反色 | `--color-inverse` | `#1D1D1F` | `#F5F5F7` | 深色轻提示、工具提示 |
| 遮罩 | `--color-overlay` | 36% 深炭 | 56% 黑 | 模态框后面；轻，不压黑 |
| 雾面 | `--color-nav` / `--color-glass` | 72% / 78% 白 | 72% / 78% 炭灰 | 配 `backdrop-filter` 用 |
| 焦点 | `--color-focus` | 38% 海蓝 | 50% 亮海蓝 | 3px 焦点光晕 |

- **硬件插画变量** `--device-body` `--device-body-2` `--device-edge` `--device-glass` `--device-wall` `--device-wall-2` `--device-wall-3` `--device-ui` `--device-shine` `--device-floor`：机身、屏幕、壁纸、高光、落地投影。插画只用这几个变量（对应类 `.dv-body` `.dv-glass` …）上色，深色主题里自动换成深空灰机身。
- 状态一律「浅底 + 同色深字」，对比都在 4.7:1 以上。错误一定配图标和一句「怎么改」。
- 大致用量：画布 70%、雾灰 18%、深炭 8%、海蓝 4% 以内。

## 字体

- 黑体 `--font-sans`：系统界面字体，拉丁字母走系统 UI 字体，中文落到苹方 / 冬青黑体 / 思源黑体。没有网络字体。
- `--font-display` 默认同黑体，只是字重更高、字距更紧。
- 等宽 `--font-mono`：代码、序列号、色值。
- 数字：`.num` 或 `--numeric`（tabular-nums），价格、规格、指标都等宽对齐。

字号阶梯（px）：

| 档 | 变量 | 字号 / 行高 · 字重 | 用途 |
| --- | --- | --- | --- |
| Display | `--text-8xl` | 80 / 1.06 · 700 · -0.025em | 首屏大标题 `.display` |
| Title 1 | `--text-6xl`（产品名 `--text-7xl` 56） | 48 / 1.18 · 700 · -0.025em | 产品名、页面标题 `.title-1` |
| Title 2 | `--text-5xl` | 40 / 1.18 · 600 · -0.025em | 区块标题 `.title-2` |
| Title 3 | `--text-3xl` | 28 / 1.25 · 600 · -0.015em | 小节、设置页标题 `.title-3` |
| Headline | `--text-xl` | 21 / 1.35 · 600 | 卡片标题 `.headline`、导语 `.lead` |
| Body | `--text-lg` | 17 / 1.75 · 400 | 正文 `.body` |
| Callout | `--text-md` | 15 / 1.6 · 400 | 界面、清单、按钮 `.callout` |
| Footnote | `--text-sm` | 13 / 1.6 · 400 | 脚注、组标题 `.footnote` |
| Caption | `--text-xs` | 12 / 1.4 · 500 | 角标、单位 `.caption` |

- 指标大数字 `.metric-value`：56px（`-md` 48、`-xl` 104），字距 -0.035em，单位 `.metric-unit` 降到 24px 次文字。
- 中文细节：标题不加句号以外的装饰；中文和数字、西文之间加空格；引号用「」。

## 间距、圆角、阴影

- 间距 4px 起步：`--space-1` 4 · 2 8 · 3 12 · 4 16 · 5 20 · 6 24 · 7 32 · 8 40 · 9 48 · 10 64 · 11 80 · 12 96 · 13 128。组件内 8–24，卡片之间 16–20，区块之间 48–80，首屏 96–128。
- 版心 `--container` 1200px，两侧 `--gutter` 40px；正文一行 `--measure` 34em。
- 控件高度：`--control-sm` 32 · `md` 40 · `lg` 48 · `xl` 56；输入框 44。
- 圆角：`--radius-xs` 6（角标）· `sm` 8（小按钮、菜单项）· `md` 10（控件、规整按钮）· `lg` 14（菜单、分组清单）· `xl` 18（卡片、模态框）· `2xl` 28（展示台、Bento）· `full` 999（胶囊按钮、开关、分段控制器）。
- 阴影：`--shadow-xs`（白卡贴雾灰）· `sm`（小浮层）· `md`（卡片悬停、下拉菜单）· `lg`（模态框、轻提示）。深色主题改用一圈 6% 亮边 + 深投影。白卡放白底时用 `--ring-hairline` 一圈发丝边，不用阴影。
- 雾面：`--blur-nav` 16px + `--saturate-nav` 180%。
- 动效：`--ease` cubic-bezier(.32, .72, 0, 1)，`--dur-fast` 140ms、`--dur` 220ms、`--dur-slow` 420ms；按下 0.98 轻缩放，不弹、不晃。

## 组件

### 雾面顶栏 `.navbar`
贴顶 52px，`--color-nav` 半透明白 + 背景模糊，底部一道发丝线。结构：`.navbar-inner` > `.navbar-brand`（`.brand-mark` + 名字）、`.navbar-links`（当前项 `aria-current` 铺雾灰胶囊）、`.navbar-actions`（一个小号胶囊主按钮）。在卡片里做演示时加 `.navbar-static`。
- 宜：链接 5–8 个、13px 次文字；右侧最多一个实心按钮。
- 忌：导航条铺实色或加粗投影；把它用在页面中段。

### 首屏展示卡 `.showcase`
雾灰底、28px 圆角，文字居中在上、硬件插画在下贴底。`.new-tag` 小胶囊 +`.title-1`（56px 产品名）+ `.lead` 一句话 + 两个胶囊按钮（主要 + 描边）。左右分栏用 `.showcase-split`。插画用 `<svg class="device">`，形状类 `.dv-*`，放进 `<symbol>` 后用 `<use>` 引用，深色里自动换色。
- 宜：一句话讲一个卖点；四周留白至少 64px。
- 忌：插画加渐变背景、光晕和反射倒影。

### 产品卡 `.product-card`
雾灰底 18px 圆角：上面眉题 + 名称 + 一句话，中间插画，底部价格 + 小号胶囊按钮。悬停浮起 2px 并加 `--shadow-md`。外观选择用 `.finishes` > `.finish`（`--sw` 填机身色，`aria-pressed` 选中加海蓝外圈）。

### 规格对比矩阵 `.compare`
`<table class="compare">`，第一列是规格名（次文字）。分组行 `.compare-group`：13px 加粗组名，下方一道 2px 深炭线。推荐列每个单元格加 `.is-featured` 铺海蓝浅底，表头放 `.badge-pill`「推荐」、表尾放实心按钮，首尾单元格自动圆角。有 / 无用 `.yes`（海蓝实心勾）和 `.no`（灰短横）。
- 宜：3–4 列；补充说明用 `<small>` 放在数值下面。
- 忌：用红叉表示「没有」；推荐列再加粗边框。

### 按钮 `.btn`
层级从重到轻：`.btn-primary`（实心海蓝）→ `.btn-secondary`（雾灰）→ `.btn-tinted`（海蓝浅底）→ `.btn-outline`（描边）→ `.btn-plain`（纯文字）。破坏性：`.btn-danger`（浅底）、`.btn-danger-solid`（只在确认框里用）。深色按钮 `.btn-dark`。形状：默认 10px，`.btn-pill` 胶囊；尺寸 `.btn-sm` `.btn-lg` `.btn-xl`；`.btn-icon` 圆形图标按钮；`.btn-block` 撑满；`.btn-group` 并排。
- 宜：一屏一个实心海蓝；按钮文字写动作（「抹掉」「购买」）。
- 忌：胶囊和方角混排；按钮加渐变、外发光。

### 胶囊分段控制器 `.segmented`
雾灰槽、3px 内边距，选中段是浮起的白块（`aria-pressed="true"`）。变体：`.segmented-rect`（10px 规整）、`.segmented-lg`、`.segmented-block`（撑满）。管 2–5 个互斥选项。

### 圆角拨动开关 `.switch`
51×31，`role="switch"` + `aria-checked`；开是海蓝、关是 `--color-track`，白色圆钮带极轻投影。`.switch-sm` 用在表格行内。开关拨下去立即生效；需要保存才生效的用复选框。

### 步进滑块 `.slider`
静态 CSS 轨道：`.slider` 上设 `--value`（0–100），里面放 `.slider-track` > `.slider-fill`、可选 `.slider-steps`（刻度）和 `.slider-thumb`。两侧图标用 `.slider-row`，下方档位名用 `.slider-labels`。步进器 `.stepper`：减号、`<output>`、加号。

### 设置分组清单 `.settings-group`
缩进的 14px 圆角分组，组标题 `.settings-title` 在外（13px 次文字、左缩进 16px），说明 `.settings-note` 在下。每行 `.settings-row`：`.settings-icon`（雾灰底 + 深炭线；最重要的一项可用 `.settings-icon-blue`）、`.settings-label`、右侧 `.settings-value` / `.switch` / `.chevron` 三选一。带图标的组加 `.settings-group-icons`，分隔线从文字开始、不穿过图标。危险操作单独一组 `.settings-row-danger` 居中红字。
- 宜：一组 3–7 行；数值用次文字。
- 忌：每个图标一种颜色。

### 指标 Bento `.bento`
12 栏网格、16px 间距。`.tile`（4 栏）、`.tile-half`（6）、`.tile-wide`（8）、`.tile-full`、`.tile-tall`（跨两行）；底色 `.tile`（雾灰）、`.tile-white`、`.tile-blue`（海蓝浅底，数字变海蓝）、`.tile-ink`（深炭底）。里面放 `.metric`（`.metric-eyebrow` + `.metric-value` + `.metric-unit`）和一句 `.metric-label`；可配 `.spark` 折线、`.ring` 圆环、`.meter` 条形对比、`.delta` 涨幅。
- 宜：一格一个数字，并写清和谁比。深炭卡、海蓝卡一屏各最多一张。
- 忌：一格塞三个数字；数字没有单位和参照。

### 表单 `.field`
`.label` 在上（可带 `<small>` 选填说明），`.input` / `.select` / `.textarea` 44px 高、10px 圆角、1px 控件边。聚焦：1.5px 海蓝边 + 4px 光晕。校验：`.field.is-invalid` 换珊瑚红边并在下方放 `.error-text`（图标 + 怎么改）；`.is-valid` 苔绿边 + `.state-ico`；提示 `.hint`；计数 `.counter`。带图标或单位用 `.input-group`（`.input-affix`）。搜索框 `.search`。复选 / 单选 `.check` `.radio`，大号选项卡片 `.option`。

### 反馈
- 提示条 `.notice`（信息）/ `-success` / `-warning` / `-danger` / `-neutral`：浅底 + 图标 + 标题 + 一句说明 + 可选动作。
- 轻提示 `.toast`：雾面胶囊 + `--shadow-lg`，两到四秒自己消失，只说结果；深色版 `.toast-dark`。
- 模态框 `.scrim` > `.modal`：白卡 18px 圆角、`--shadow-lg`；标题是一个问题，正文说后果，按钮右下、破坏性放最右。静态演示把 `.scrim-inline` 放进相对定位的盒子。
- 弹出菜单 `.menu` > `.menu-item`（悬停 / 选中铺海蓝），分隔 `.menu-sep`，危险项 `.is-danger`。
- 进度 `.progress`、圆环 `.ring`、加载 `.spinner`、空状态 `.empty`、头像 `.avatar`、骨架 `.skeleton`、标签 `.tag`、角标 `.badge`、状态点 `.dot`、标签页 `.tabs`、面包屑 `.breadcrumb`、筛选 `.chip`。

## 深空炭灰（深色主题）

给 `<html>` 或某一块加 `data-theme="dark"`：画布 `#111113`、表面 `#1C1C1F`、次表面 `#2A2A2F`、浮起 `#232327`；雾白字 `#F5F5F7`（17.3:1）、次文字 `#A1A1AA`（7.4:1）。实心海蓝换成 `#1F6FD6`（白字 4.9:1），海蓝文字调亮到 `#4C9EF7`（6.8:1）。深色里高度靠「亮一档的表面 + 6% 亮边」，不靠阴影。网页要跟随系统时，把选择器换成 `@media (prefers-color-scheme: dark) { :root { … } }`。

## 宜 / 忌速查

- 宜：大面积留白，区块间距 48–80px；白卡放雾灰、雾灰卡放白底。
- 宜：标题字距收紧、数字等宽；一屏一个实心海蓝按钮。
- 宜：错误配图标和「怎么改」；破坏性操作永远有「取消」。
- 忌：第二种品牌色、渐变按钮、霓虹光晕、粗投影。
- 忌：彩虹图标、胶囊与方角混排、用模态框通知结果。
- 忌：在样张或实际设计里出现真实品牌名；示例邮箱统一用 hello@example.com。
