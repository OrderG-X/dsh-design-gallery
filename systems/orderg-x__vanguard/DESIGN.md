# 锋线 Vanguard

面向游戏客户端与电竞赛事转播 HUD 的战术设计系统：深曜石底盘、装甲炭面、45° 切角面板与电光青单主色纪律，配合绯红、战术琥珀、脉冲绿三色作战语义。覆盖分段生命护盾能量条、技能冷却键位槽、战术小地图雷达框、5v5 赛后战绩统计表、匹配大厅组队卡与四强淘汰赛对阵树，另附赛事演播室高对比浅色复盘主题。

A tactical HUD design system for game clients and esports broadcasts: obsidian chassis, armored charcoal surfaces, 45-degree chamfered panels and electric-cyan focus discipline paired with crimson, tactical amber and pulse green combat semantics. Includes segmented vitals bars, skill cooldown slots, radar minimap, 5v5 match scoreboard, squad lobby cards, tournament bracket tree and a high-contrast studio light review theme.

文件：`tokens.css`（双主题变量）、`components.css`（战术 HUD 组件样式）、`components.html`（完整组件样张）。使用时先引入 `tokens.css`，再引入 `components.css`，给 `body` 加 `class="hud"`；切演播室浅色复盘主题时给根元素或局部容器加 `data-theme="light"`。

样张中的《星穹突围》与「玄风」「烈隼」「苍狼」「极光」战队均为虚构演示内容。

## 适合做什么 / 别拿它做什么

适合竞技射击与战术类游戏客户端 HUD、电竞直播包装、赛后数据大屏、战队复盘、组队大厅和排行榜。别用于长文博客、轻量阅读和柔和的生活消费界面。

## 三种现成的页面排法

- **战术复盘**。中间六成给场地图，左右各两成排列队员，比分在上。手机先看地图和时点，再并排看两队生命条。
- **赛后详情与排行**。比分占上方四分之一，下方按队分段排战绩，胜负优先于个人数据。手机保留姓名、击败和阵亡，助攻与评分放在每行下方。
- **淘汰赛程**。左半放两场半决赛，右半仅放决赛与晋级线。手机改成上下两轮，重复写晋级队名，避免长线穿字。

## 容易做俗的地方

不要给准星、边框和每个数字都加光晕。地图标记同时用圆形与菱形区分队伍，席位号始终对应名册。虚线只连两个采样点，不能据此推断实际路线。

首屏以 `.arena` 复盘双闸站第 16 回合，比分记录已完成的 15 回合。圆形与菱形分别对应两队各五个席位。下方组队、雷达和战绩演示是另一场虚构比赛。

## 核心原则

1. **单主色霓虹纪律**：电光青 `#00D8F5` 是唯一主聚焦色，用于护盾、选中态、主操作与己方标识；其余三色严格按战斗语义出现，不混用装饰。
2. **45° 切角几何**：通过 `clip-path` 切角（6px / 10px / 16px 三档）与 1px 战术线框建立硬朗锐利的军工竞速轮廓，拒绝圆润大圆角。
3. **微斜动势与等宽数字**：大标题采用 `italic` 800 字重配合 `-0.02em` 字距制造速度感；血量、冷却秒数、比分与 KDA 一律 `tabular-nums`，跳动不抖位。
4. **高对比零遮挡**：所有正文与次要信息对深底对比度均 ≥ 5.5:1；实底高亮按钮配深曜石文字（电光青底配 `#06131A` 达 10.9:1），确保转播推流压缩后依然清晰。
5. **双场景无缝切换**：默认深色实战 HUD 适配暗光对局与赛事大屏；`data-theme="light"` 面向演播室强光复盘与数据战报。

## 颜色与对比度规范

深色实战 HUD（默认 `data-theme="dark"`），对比度按 WCAG 2.1 实算：

| 角色 | 变量 | 色值 | 对比度（实算） | 用途 |
| --- | --- | --- | --- | --- |
| 深曜石底盘 | `--color-bg` | `#090B10` | 正文 17.8:1 | 全局页面背景 |
| 装甲炭面 | `--color-surface` | `#121722` | 正文 16.2:1 | HUD 卡片、战绩面板 |
| 高亮面板 | `--color-surface-2` | `#1A2232` | 正文 14.4:1，次灰 6.4:1 | 表头、键位槽、激活行 |
| 战术线框 | `--color-line` | `#2B364C` | 装饰分隔 | 1px 面板边框、表格分割 |
| 主正文 | `--color-text` | `#F0F4FA` | 对 bg 17.8:1 | 标题、数值、正文 |
| 次要灰 | `--color-muted` | `#96A5BE` | 对 bg 7.9:1，对 surface 7.2:1 | 标签、单位、辅助说明 |
| 电光青 | `--color-primary` | `#00D8F5` | 对 bg 11.4:1；配 `#06131A` 10.9:1 | 聚焦、护盾、主按钮、己方 |
| 绯红 | `--color-danger` | `#FF3B5C` | 对 bg 5.7:1；深底小字 `#FF6B84` 5.8:1 | 敌方、低血危急、阵亡 |
| 战术琥珀 | `--color-warning` | `#FFB020` | 对 bg 10.8:1；配 `#171002` 10.3:1 | 充能、大招就绪、MVP |
| 脉冲绿 | `--color-success` | `#22E58A` | 对 bg 11.9:1；配 `#04170E` 11.2:1 | 队友、增益、匹配就绪 |

演播室浅色复盘主题（`data-theme="light"`）：底色 `#EDF1F7`，面板 `#F8FAFD`，正文 `#0B101A`（16.8:1），次要灰 `#47556B`（6.7:1）；主色压深为 `#00768C`（白字 5.3:1），绯红 `#C81E3E`（白字 5.7:1），琥珀 `#B45309`（白字 5.0:1），脉冲绿 `#0E7A4B`（白字 5.4:1）。

## 字体与切角间距

- **大标题**：`--font-display`，`font-style: italic`，`font-weight: 800`，`letter-spacing: -0.02em`。
- **界面正文**：`--font-sans`，14px 起步，行高 1.6。
- **战绩数字与编号**：`--font-mono` 配合 `font-variant-numeric: tabular-nums`。
- **切角阶梯**：`--cut-sm: 6px`（徽章、按键、技能槽）、`--cut-md: 10px`（HUD 卡片、小队卡）、`--cut-lg: 16px`（主视窗、对阵容器）。
- **间距阶梯**：4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 88px。

## 招牌组件一览

- **分段生命 / 护盾 / 能量条** `.vitals` / `.vital-track`：轨道内置分段刻度遮罩，填充宽度严格按数学百分比计算（如 168/200 = 84%）。
- **技能冷却与键位槽** `.skill-grid > .skill-slot`：顶部键位标 `Q / E / C / X`，支持 SVG 环形冷却进度与终极技就绪琥珀发光态 `.is-ult-ready`。
- **战术小地图雷达框** `.radar-frame`：深凹槽视窗内嵌 SVG 掩体地形、扇形扫描、友方 5 蓝点、侦测 3 红点与 A / B 目标点。
- **5v5 赛后战绩统计表** `.scoreboard`：双队比分头 + 等宽数据列（击杀 / 阵亡 / 助攻 / 评分），队内总击杀与对手总阵亡严格口径一致。
- **匹配大厅组队卡** `.lobby-card`：3 人小队成员就绪态 + 切角段位徽章 + 主匹配动作按钮。
- **四强淘汰赛对阵树** `.bracket-wrap` / `.bracket-svg`：半决赛 2 场经 SVG 折线连入决赛，含比分牌与晋级高亮。

## 适用场景

- 适合：竞技射击/战术类游戏客户端 HUD、电竞赛事直播包装与赛后数据大屏、战队复盘工具、游戏匹配大厅与排行榜。
- 不太适合：轻量阅读应用、长文博客或柔和生活消费类界面。

## In English

Vanguard is a tactical HUD design system built for competitive game clients and esports broadcast overlays. It pairs an obsidian chassis (`#090B10`) and armored charcoal panels (`#121722`) with 45-degree chamfered geometry and a strict single-accent electric cyan (`#00D8F5`, 10.9:1 against `#06131A` ink). Combat semantics use crimson (`#FF3B5C`), tactical amber (`#FFB020`), and pulse green (`#22E58A`). Italic 800-weight display headings create kinetic tension while tabular numerals keep vitals, cooldowns, and KDA tables rock-steady. A studio light theme (`data-theme="light"`) adapts the same tokens for high-contrast broadcast review desks.
