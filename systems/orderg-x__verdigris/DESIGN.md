# 青瓷 Verdigris

给精准临床、数字医疗、生命科学和个人健康管理用的冷静精密设计系统：医用瓷白画布、薄荷石面分层、深翠墨文字。青瓷绿只留给可以操作的东西；正常、关注、危急三种分诊色只出现在体征、检验判读和告警里。像一台校准过的监护仪：安静、清楚、数字对得齐。
A calm, precise system for clinical care, digital health, life sciences and personal health tracking: a porcelain-white canvas, mint stone surfaces, deep teal-ink type, celadon reserved for actions, and three strict triage colors reserved for vitals, lab flags and alerts.

文件：`tokens.css`（设计变量，含「夜班病房」深色主题）、`components.css`（组件类，全部取变量）、`components.html`（组件样张）。新设计里先 link `tokens.css`，再 link `components.css`；`<body class="canvas">` 铺上画布色和默认字体。

## 原则

1. **颜色有纪律**。青瓷绿 `#0F766E` 只给按钮、链接、选中、开关、焦点；正常 / 关注 / 危急只给体征、检验判读和告警。流程状态（在院、执行中、已预约）用中性或青瓷胶囊，绝不借用分诊色。
2. **异常从不只靠颜色**。分诊一律「颜色 + 形状 + 文字」三重编码：正常是圆形对勾、关注是三角形、危急是八边形；数值异常再加箭头 ↑↓ 和「偏高 / 偏低」。
3. **数字先于装饰**。所有数字等宽（`tabular-nums`），体征主数值 40–56px 粗体，单位降到 12–14px 次级色；区间写「3.9–6.1」，上限写「< 3.4」。
4. **层次靠材质，不靠阴影**。瓷白画布上放薄荷石面的槽，槽里放纯白卡；阴影最多两层、透明度不超过 12%，只给真正浮起来的东西。
5. **病房也要看得清**。正文 ≥ 4.5 : 1（实际 16.62 : 1），最小字号 12px，点击目标 ≥ 24×24；夜班病房深色主题低眩光，不用纯黑纯白。

## 颜色

所有对比度按 WCAG 2.x 相对亮度公式计算，取两位小数后舍去，与 `components.html` 的对比度矩阵逐项一致。

### 日间门诊（浅色，默认）

| 角色 | 变量 | 色值 | 用在哪 · 对比度 |
| --- | --- | --- | --- |
| 医用瓷白 · 画布 | `--color-bg` | `#FAFDFC` | 整页底色；深翠墨字 16.62 : 1 |
| 薄荷石面 · 表面 | `--color-surface` | `#EFF5F3` | 卡片槽、分组、侧栏；深翠墨字 15.41 : 1 |
| 次表面 | `--color-surface-2` | `#E3EDEA` | 表头、分段槽、按下态；深翠墨字 14.23 : 1，次级字 5.68 : 1 |
| 浮起纯白 | `--color-elevated` | `#FFFFFF` | 槽里的白卡、监护卡、弹层；深翠墨字 17.01 : 1 |
| 轻边线 | `--color-line` | `#D5E2DE` | 行间分隔、卡片描边、刻度底；深翠墨字 12.77 : 1 |
| 控件边 | `--color-line-strong` | `#6B8781` | 输入框、单选、复选；对瓷白 3.79 : 1、对石面 3.51 : 1、对白 3.88 : 1（非文字 ≥ 3 : 1） |
| 深翠墨 · 主文字 | `--color-text` | `#0F1F1D` | 标题、正文、体征数值；对瓷白 16.62 / 对石面 15.41 / 对白 17.01 |
| 次级文字 | `--color-muted` | `#47605B` | 单位、说明、表头；对瓷白 6.63 / 对石面 6.15 / 对白 6.79 |
| 青瓷绿 · 主交互 | `--color-primary` | `#0F766E` | 主按钮、开关、选中；白字 5.47 : 1 |
| 青瓷悬停 | `--color-primary-hover` | `#115E59` | 悬停、按下；白字 7.58 : 1 |
| 青瓷浅底 | `--color-primary-soft` | `#E1F1EE` | 选中行、当前导航、流程胶囊；青瓷字 4.69 : 1 |
| 青瓷作文字 | `--color-primary-text` | `#0F766E` | 链接、幽灵按钮；对瓷白 5.34 / 对石面 4.95 / 对白 5.47 |

### 分诊语义（只给体征、检验判读、告警）

| 级别 | 变量 | 实心底 · 白字 | 作文字（对瓷白 / 石面 / 白） | 浅底上的字 | 形状 |
| --- | --- | --- | --- | --- | --- |
| 正常 | `--color-normal` `#15803D` | 5.01 : 1 | 4.90 / 4.54 / 5.01 | `-strong #166534` 对 `-soft #E7F4EB` 6.29 : 1 | 圆形 + 对勾 |
| 关注 | `--color-caution` `#B45309` | 5.02 : 1 | 4.90 / 4.54 / 5.02 | `-strong #92400E` 对 `-soft #FBF0E1` 6.29 : 1 | 三角形 + 感叹号 |
| 危急 | `--color-critical` `#B91C1C` | 6.47 : 1 | 6.32 / 5.86 / 6.47 | `-strong #991B1B` 对 `-soft #FBEBEB` 7.19 : 1 | 八边形 + 感叹号 |

- 实心徽标、按钮用 `--color-status-ink`（浅色主题白字）；浅底上的字一律换深一档的 `-strong`，不要把 `#15803D` / `#B45309` 直接放在浅底上。
- 量尺正常区间用 `--color-normal` 34% 透明度；落点标记默认深翠墨，关注 / 危急时换对应分诊色。
- 大致用量：瓷白与石面 80%、深翠墨与次级字 15%、青瓷 4% 以内、分诊色只在有临床意义的地方出现。

### 夜班病房（深色，`data-theme="dark"`）

| 角色 | 变量 | 色值 | 对比度 |
| --- | --- | --- | --- |
| 深松墨 · 画布 | `--color-bg` | `#0C1514` | 正文 15.94 : 1 |
| 面板 | `--color-surface` | `#13211F` | 正文 14.27 : 1 |
| 次表面 | `--color-surface-2` | `#1B2E2B` | 正文 12.26 : 1，次级字 6.56 : 1 |
| 浮起 | `--color-elevated` | `#182826` | 正文 13.18 : 1 |
| 轻边线 / 控件边 | `--color-line` / `--color-line-strong` | `#26403C` / `#5E7D77` | 控件边对画布 4.12 : 1、对面板 3.69 : 1 |
| 正文 | `--color-text` | `#E6F0EE` | 对深松墨 15.94 / 面板 14.27 / 浮起 13.18 |
| 次级文字 | `--color-muted` | `#9DB5B0` | 对深松墨 8.53 / 面板 7.64 / 浮起 7.05 |
| 青瓷亮 · 主交互 | `--color-primary` | `#2DD4BF` | 实心配深墨字 9.95 : 1；作文字对深松墨 9.95 / 面板 8.91 / 浮起 8.23 |
| 青瓷亮悬停 | `--color-primary-hover` | `#5EEAD4` | 深墨字 12.52 : 1 |
| 青瓷深底 | `--color-primary-soft` | `#0F2E2A` | 青瓷亮字 7.80 : 1 |
| 正常 | `--color-normal` | `#4ADE80` | 深墨字 10.63；作文字 10.63 / 9.52 / 8.79；`-strong #86EFAC` 对 `-soft #10291B` 11.03 |
| 关注 | `--color-caution` | `#FBBF24` | 深墨字 11.10；作文字 11.10 / 9.94 / 9.17；`-strong #FCD34D` 对 `-soft #2B2210` 10.87 |
| 危急 | `--color-critical` | `#F87171` | 深墨字 6.70；作文字 6.70 / 6.00 / 5.54；`-strong #FCA5A5` 对 `-soft #311718` 8.73 |

- 深色里实心按钮和分诊实心底一律配深墨字 `#0C1514`（`--color-primary-ink` / `--color-status-ink`），不用白字。
- 深色里高度靠「亮一档的表面 + 一圈极淡亮边」，不靠阴影。

## 字体

- 只用系统字体：`--font-sans` 拉丁字母走 `system-ui`，中文落到苹方 / 冬青黑体 / 思源黑体；`--font-mono` 用于色值、编号。没有网络字体。
- 数字：`.num` 或 `font-variant-numeric: var(--numeric)`（`tabular-nums`）。体征、剂量、检验值、时间、日期全部等宽。

| 档 | 变量 | 字号 / 行高 · 字重 | 用途 |
| --- | --- | --- | --- |
| 首屏 | `--text-5xl` | 48 / 1.15 · 700 | `.title-display` |
| 页面标题 | `--text-4xl` | 36 / 1.2 · 700 | `.title-1` |
| 区块标题 | `--text-3xl` | 28 / 1.25 · 700 | `.title-2` |
| 小节 | `--text-2xl` | 21 / 1.35 · 600 | `.title-3`、患者姓名 |
| 卡片标题 | `--text-xl` | 18 / 1.4 · 600 | `.headline` |
| 正文 | `--text-lg` | 16 / 1.75 · 400 | `.body` |
| 界面 | `--text-md` | 14 / 1.6 · 400 | 按钮、表格、输入 `.callout` |
| 说明 | `--text-sm` | 13 / 1.6 · 400 | 时间戳、参考范围 `.footnote` |
| 单位 · 刻度 | `--text-xs` | 12 / 1.4 · 500 | 单位、角标 `.caption`；最小就是 12 |
| 体征数值 | `--text-vital` / `--text-vital-lg` | 40 / 56 · 700 · -0.02em | `.vital-value`、监护大屏 |

## 间距、圆角、阴影、目标

- 间距 4px 起步：`--space-1` 4 · 2 8 · 3 12 · 4 16 · 5 20 · 6 24 · 7 32 · 8 40 · 9 48 · 10 64 · 11 80 · 12 96。组件内 8–20，卡片之间 16–20，区块之间 64–96。
- 版心 `--container` 1200px，两侧 `--gutter` 32px。
- 控件：`--control-sm` 32 · `md` 40 · `lg` 48；点击目标下限 `--target-min` 24px（单选、复选、范围拖柄都是 24×24）。
- 圆角：`--radius-xs` 4 · `sm` 6（徽标）· `md` 8（控件、按钮）· `lg` 12（卡片、监护格）· `xl` 16（大面板）· `full`（胶囊、开关）。
- 阴影：`--shadow-xs`（卡片贴底）· `sm`（小浮层）· `md`（悬停、菜单）。深色主题换成亮边 + 深投影。
- 动效：`--dur-fast` 120ms、`--dur` 200ms，`--ease` cubic-bezier(.2, .7, .2, 1)；不弹、不闪，病区屏幕不做闪烁告警动画。

## 组件

### 贴顶栏 `.topbar`
贴顶 56px，九成瓷白 + 背景模糊，底部一道轻边线。结构：`.topbar-inner` > `.brand`（`.brand-mark` + 名字）、`.topbar-links`（当前项 `aria-current` 铺青瓷浅底）、`.topbar-actions`。**放进卡片里做演示时必须加 `.topbar-static`**（`position: static`），否则滚动时会盖住内容。

### 按钮 `.btn`
`.btn-primary`（实心青瓷）→ `.btn-secondary`（白底 + 控件边）→ `.btn-ghost`（青瓷字）；危急操作 `.btn-critical`（实心危急红）、`.btn-critical-soft`（浅底）。尺寸 `.btn-sm` 32 / 默认 40 / `.btn-lg` 48；`.btn-icon` 方形图标按钮；`aria-disabled="true"` 为不可用（次表面 + 次级字 5.68 : 1）。
- 宜：一屏一个实心青瓷；按钮写动作「确认医嘱」「加入日程」。
- 忌：用分诊绿做「提交」按钮；危急红做普通删除。

### 状态胶囊 `.pill` 与分诊徽标 `.triage`
- `.pill` 管流程：默认中性、`.pill-primary`（在院、执行中）、`.pill-outline`（待确认）。临床提醒（过敏、跌倒风险）属于告警，可用 `.pill-critical` `.pill-caution` `.pill-normal`。
- `.triage` 管判读：`.triage-normal` `.triage-caution` `.triage-critical` 实心；加 `.triage-soft` 为浅底；`.triage-sm` 用在表格和体征格里。永远带形状图标和文字。

### 告警条 `.alert`
`.alert-normal` / `-caution` / `-critical`：浅底 + 左侧 4px 色条 + 形状图标 + 标题 + 一句「怎么办」。危急告警用 `role="alert"`，必须配「已知悉」类确认动作。

### 表单 `.field`
`.label`（可带 `<small>` 单位或必填）、`.input` / `.select`（放进 `.select-wrap`）40px 高、8px 圆角、控件边 `#6B8781`；带单位用 `.input-group` + `.affix`。聚焦：青瓷边 + 3px 光晕。校验失败 `.field.is-invalid` 换危急红边，并在下方放 `.error-text`（图标 + 可录入范围 + 怎么改）。占位字用次级色，不用更浅的灰。

### 范围筛选 `.range`、开关 `.switch`、单选复选 `.choice`、分段 `.segmented`
- `.range` 设 `--from` / `--to`（0–100），两个 24px 拖柄 `role="slider"`；下方 `.range-labels` 写两端和当前值。
- `.switch`：44×26，`role="switch"` + `aria-checked`；放进 `.toggle-row` 并写一句影响范围。
- `.choice`：24px 单选 / 复选，整行可点。`.segmented`：2–4 个互斥视图。

### 患者信息条 `.patient`
头像字 + 姓名（性别 · 年龄）+ `.patient-meta`（住院号、床位、入院日、主治、诊断，值用深翠墨加粗）+ 右侧提醒胶囊。过敏永远放在第一位。

### 生命体征监测条 `.monitor` > `.vital`
`.monitor-head`（标题、最近测量时间、视图切换）+ `.monitor-grid` 四格。每格：`.vital-head`（标签 + 分诊徽标）→ `.vital-value`（40px 等宽大数 + `.vital-unit`）→ `.vital-viz`（`.vital-wave` 波形，或 `.scale` 区间量尺）→ `.vital-foot`（参考范围、24 小时区间、部位）。
- 波形：SVG `preserveAspectRatio="none"` + `vector-effect="non-scaling-stroke"`，线色 `--color-wave`，网格 `--color-wave-grid`。

### 检验参考区间量尺 `.lab` + `.scale`
每行：`.lab-name`（中文名 + 缩写）、`.lab-value`（等宽数值 + 单位；异常加 `.is-high` 和 ↑）、量尺 + 参考值 + 判读徽标。`.scale` 设 `--lo` `--hi`（正常区间）和 `--pos`（落点），全部按显示量程换算成 0–100。

### 医嘱与随访排程 `.table`
表头次表面底 12px 次级字；剂量、频次、时间分列，数字等宽；第二行说明用 `<small>`。状态列只用流程胶囊。剂量、频次、日期要彼此对得上（如加用他汀 4 周后复查）。

### 诊疗时间线 `.timeline` > `.tl`
左列时间（日期 + `<small>` 时刻），中列节点 `.tl-dot`（`.is-done` 实心、`.is-caution` 关注色），右列标题 + 一句说明。严格按时间先后排列。

## 夜班病房（深色主题）

给 `<html>` 或某一块加 `data-theme="dark"`：画布 `#0C1514`、面板 `#13211F`、浮起 `#182826`；正文 `#E6F0EE`（15.94 : 1）、次级 `#9DB5B0`（8.53 : 1）；交互换高辨识青瓷亮 `#2DD4BF`，实心按钮配深墨字 9.95 : 1。分诊色整体提亮一档，浅底换成同色深底。要跟随系统时，把选择器换成 `@media (prefers-color-scheme: dark) { :root { … } }`。

## 宜 / 忌速查

- 宜：一个数值配一个单位、一个参考范围、一个判读；数字等宽右对齐。
- 宜：分诊 = 颜色 + 形状 + 文字；异常值再加 ↑↓。
- 宜：卡片里的示范顶栏用 `.topbar-static`；示例数据一律虚构。
- 忌：拿分诊色做品牌色、装饰或流程状态；把 `#15803D` 放在浅底上当文字。
- 忌：比 12px 更小的字、比 24px 更小的点击目标、闪烁告警动画。
- 忌：在样张或实际设计里出现真实医疗机构名、品牌名或可扫描的码。
