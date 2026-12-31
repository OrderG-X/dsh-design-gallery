# 玄钢 Anvil

给工业 HMI 触摸屏、精密仪器仪表、能源集控中心和智能设备面板用的设计系统：深锻钢炭底、精铣铝灰边线，翠绿、冷青、琥珀、警示红四色只按安全语义出现。为防误触、远距易读和硬朗精密而生：48px 工业按键、等宽大数字读数、分段 LED 刻度、联锁告警和急停键，另带一套户外强光的浅色工业纸主题。
A rugged design system for industrial HMI touchscreens, precision instruments, energy control rooms and smart device panels: forged-steel dark surfaces, machined aluminium edges and four safety colours that are never used as decoration. Built against mis-taps, long viewing distance and harsh light: glove-friendly 48px keys, tabular big-number readouts, segmented LED meters, interlock alarms, an e-stop key and a sunlight-ready light theme.

文件：`tokens.css`（设计变量，深钢暗黑 + 户外强光两套主题）、`components.css`（组件类，全部取变量）、`components.html`（组件样张）。新设计里先 link `tokens.css`，再 link `components.css`；给 `<body>` 加 `class="hmi"`。切换主题写 `<html data-theme="light">`。
Files: `tokens.css` (design variables, dark steel + sunlight light theme), `components.css` (components, variables only) and `components.html` (the sample sheet). Link `tokens.css` first, then `components.css`, and put `class="hmi"` on `<body>`.

玄钢精工 / Anvil Control 是虚构品牌，样张里的站点、设备和数据都是演示内容。

## 适合做什么 / 别拿它做什么

适合工业 HMI 触摸屏、精密仪器仪表、能源集控中心和调度大屏、楼宇和设备面板、机房动力环境监控、实验室仪器软件，也可用于试车回放和点检交班。别用于消费营销、内容阅读或儿童产品。样张仅供回放和状态展示，不能控制设备。

## 三种现成的页面排法

- **单机回放**。左侧六成留给转速表，右侧排三条同长量程，先读转速。手机把时点选择放表前，量程接在表后。
- **参数设置表单**。左侧三成列通道，右侧七成依次放当前值、设定值、单位和确认键，越限提示就地出现。手机先选通道，再单列填写，确认区留在表尾。
- **告警追查**。最上方一行显示未解除的最高级告警，下面按 3∶2 排时间线和所选通道。手机先报通道和时间，展开再看历史。

## 容易做俗的地方

整屏加拉丝纹会盖掉刻度。只让仪器窗下沉。绿弧表示当前读数，琥珀弧标观察区，不能把亮段数当作另一个精度。样张每段占量程的 1/20，刻度为模拟工位设定。

样张中的 MX-07 只回放两组虚构采样，角度等于转速除以 3,000 再乘 260°。下方示范中的急停和接管键仅展示控件外观，不接入任何设备。

## 原则

1. **颜色只说安全**。整页是钢阶灰，不带色相。翠绿 = 运行 / 在线，冷青 = 主控制 / 选中 / 设定点，琥珀 = 预警 / 手动接管 / 待检，警示红 = 停机 / 联锁故障 / 急停。彩色不拿来点缀标题、边框、图标。
2. **状态永远有三重线索**。灯 + 文字 + 形状（或图标）一起出现。离线是空圈，待机是灰点，故障的灯会闪；色弱、强光、旧屏幕下都分得清。
3. **远距易读**。界面最小 12px，正文 14px，按键 16px，读数 36–56px。数字一律等宽（`tabular-nums`），单位做角标；小数位数全页统一。
4. **防误触**。默认按键 48px，关键执行键 56px，急停 72px；可点控件之间至少 12px。急停独立成组，外围一圈斜纹警示带。
5. **机械感来自凹凸，不来自光效**。面板浮起、按键有厚度、仪器窗凹进去，全靠内阴影；圆角只有 2px / 4px。不用外投影堆层次，不用霓虹光晕、不用紫色。

## 颜色

深钢暗黑（默认，`data-theme="dark"`）。对比度全部按 WCAG 公式实算，保留一位小数。

| 角色 | 变量 | 值 | 对比度（实算） | 用在哪 |
| --- | --- | --- | --- | --- |
| 深锻钢炭底 | `--color-bg` | `#0D1116` | 白字 16.8:1 | 页面背景 |
| 仪器面板 | `--color-surface` | `#151B22` | 白字 15.4:1 | 卡片、键盘底、弹窗 |
| 浮起面板 | `--color-surface-2` | `#1C242D` | 白字 13.9:1，次灰字 6.1:1 | 表头、按键面、提示底 |
| 按键悬停 | `--color-surface-3` | `#232D38` | 白字 12.4:1 | 按键悬停 |
| 凹槽仪器窗 | `--color-window` | `#090C10` | 白字 17.4:1 | 读数、输入框、刻度槽 |
| 清晰高亮白字 | `--color-text` | `#EDF2F7` | 对 bg 16.8:1 | 正文、读数；不用纯白 |
| 工程次灰 | `--color-muted` | `#94A3B8` | 对 bg 7.4:1，对 surface 6.8:1，对 surface-2 6.1:1 | 标签、单位、时间戳 |
| 精铣铝灰细线 | `--color-line` | `#2B3542` | 装饰分隔，不靠它辨认控件 | 行间、卡片边 |
| 控件边 | `--color-line-strong` / `--color-dim` | `#64748B` | 对 bg 4.0:1，对 surface 3.6:1（≥ 3:1） | 输入框、次级按键、刻度 |
| 运行 · 工业翠绿 | `--color-success` | `#22C55E` | 对 bg 8.3:1，对 surface 7.6:1；实底配深字 8.3:1 | 运行灯、绿柱段、正常徽章 |
| 控制 · 精密冷青 | `--color-primary` | `#0EA5E9` | 对 bg 6.8:1；实底配深字 6.8:1 | 启动键、选中、设定点、趋势线 |
| 控制小字 | `--color-primary-text` | `#38BDF8` | 对 bg 8.8:1，对 surface-2 7.3:1 | 深底上的冷青小字、编号 |
| 预警 · 安全琥珀 | `--color-warning` | `#F59E0B` | 对 bg 8.8:1；实底配黑字 8.8:1 | 预警灯、琥珀柱段、手动接管 |
| 停机 · 警示红 | `--color-danger` | `#EF4444` | 对 bg 5.0:1，对 surface 4.6:1 | 故障灯、红柱段、图标、粗线 |
| 停机小字 | `--color-danger-text` | `#F87171` | 对 bg 6.8:1，对 surface-2 5.7:1 | 深底上的红字一律用它 |
| 焦点框 | `--color-focus` | `#38BDF8` | 2px 描边，离开元素 2px | 键盘和遥控器操作时 |

- **浅底徽章**：`*-soft` 是 12%–20% 的同色浅底，上面写同色 `-text` 小字。实算：翠绿 5.8:1、冷青 6.3:1、琥珀 6.1:1、红 5.3:1，全部过 4.5:1。
- **唯一的实底徽章是琥珀**「手动接管」，黑字 8.8:1。红色不做小字实底：`#EF4444` 上写白字只有 3.8:1，只给急停键面上 20px 的粗体大字和图标（WCAG 大字：粗体 ≥ 18.66px，只要 3:1）。
- **`--color-danger` 不能当小字色**放在 surface-2 / surface-3 上（4.2:1、3.7:1）。小字用 `--color-danger-text`。
- **`--color-dim` 只给非文字**：控件边、刻度、禁用图标。它对 bg 4.0:1，不够小字用。
- **钢分九阶** `--steel-1`…`--steel-9`（`#090C10` `#0D1116` `#151B22` `#1C242D` `#2B3542` `#70819A` `#94A3B8` `#CBD5E1` `#EDF2F7`）给图表序列、占位和示意图用。换主题时它们跟着反过来，图不用重画。
- 用量大约是：钢阶 88%，次灰 9%，四个语义色合计不到 3%。一屏里红色超过两处，操作员就分不清哪个最急。

户外强光（`data-theme="light"`）。深字、粗边，语义色压深到小字也过 4.5:1；LED、柱条和急停面保留亮色填充。

| 角色 | 变量 | 浅色值 | 对比度（实算） |
| --- | --- | --- | --- |
| 工业纸背景 | `--color-bg` | `#EEF1F4` | 深字 16.7:1 |
| 仪器面板 / 凹槽 | `--color-surface` / `--color-window` | `#FAFBFC` / `#D9DFE6` | 深字 18.3:1 / 14.1:1 |
| 正文 / 次灰 | `--color-text` / `--color-muted` | `#0D1116` / `#475569` | 次灰对 bg 6.7:1，对 window 5.6:1 |
| 控件边 | `--color-line-strong` | `#68788A` | 对 bg 4.0:1，对 window 3.4:1 |
| 运行 | `--color-success` / `-fill` | `#166534` / `#16A34A` | 字对 bg 6.3:1；填充上写深字 5.7:1 |
| 控制 | `--color-primary` | `#075985` | 对 bg 6.7:1；实底写白字 7.6:1 |
| 预警 | `--color-warning` / `-fill` | `#92400E` / `#F59E0B` | 字对 bg 6.3:1；填充上写黑字 8.8:1 |
| 停机 | `--color-danger` / `-fill` | `#B91C1C` / `#DC2626` | 字对 bg 5.7:1；急停面写白字 4.8:1 |

## 字体

- 界面 `--font-sans`：系统黑体（system-ui，中文落到苹方 / 思源黑体 / 微软雅黑）。标签、按键、表格、说明都用它，字重 400 / 500 / 600 / 700。
- 读数 `--font-num`：DIN 形窄体数字（DIN Alternate → Bahnschrift → Roboto Condensed），只用 700。全部是系统自带字体，不联网、不加字体文件。
- 等宽 `--font-mono`：通道号、告警编号、时间戳、量程。
- 字号阶梯（px）：xs 12 · sm 13 · md 14（界面正文）· lg 16（按键字、输入框）· xl 20 · 2xl 24 · 3xl 32 · 4xl 44 · 5xl 56。读数另有 `--read-sm` 36 · `--read-md` 44 · `--read-lg` 56。
- 行高：读数 1，标题 1.2，按键和表格 1.4，正文 1.6。全大写的小标签字距 0.1em，按键和标题 0.04em。
- 数字：`.num` / `.readout` 自带 `tabular-nums`。小数位数同一测点全页统一；超过 4 位整数改用 k / M 前缀，读数区不换行。
- 单位：`.unit`，12px、600、次灰，贴着数字顶部当角标（`kW` `MPa` `℃` `RPM` `%`）。

## 间距、线、圆角、凹凸

- 间距 4px 起步：`--space-1` 4 · `-2` 8 · `-3` 12 · `-4` 16 · `-5` 24 · `-6` 32 · `-7` 48 · `-8` 64 · `-9` 96 · `-10` 128。面板内边距 16，面板之间 24，分区之间 48 以上。
- 线：`--rule-thin` 1px 分行和卡片边 · `--rule-mid` 2px 开分区、告警表头 · `--rule-thick` 3px 只给联锁故障这种最高级。
- 圆角：`--radius-sm` 2px（按键、输入框、徽章）· `--radius-md` 4px（面板、弹窗）· `--radius-full` 只给灯和急停。
- 凹凸全靠内阴影：`--shadow-raise` 面板浮起 · `--shadow-key` 按键厚度 · `--shadow-recess` 凹槽仪器窗 · `--shadow-press` 按下 · `--shadow-pop` 只给弹窗和轻提示。
- 刻度：`.ticks` 是一条每 5% 一格、每 25% 一道主刻度的尺；LED 柱表的段位本身就是刻度。
- 动效：`--dur-fast` 80ms（按压行程）· `--dur` 160ms（颜色、滑块）· `--dur-blink` 1000ms（只有未确认的故障灯闪）。系统开了「减少动态效果」时全部关掉。

## 触控与安全规范

1. **点按目标**：默认 48 × 48px 起步；启动、停止、写入这类关键执行键 56px；急停 72px 圆面加 104px 警示圈。`--control-sm` 40px 只给鼠标操作的非关键工具条，触摸屏上不要用。
2. **间距**：可点控件之间至少 `--tap-gap` 12px，相邻的两个执行键之间建议 16px 以上。不要把「启动」「停止」做成紧贴的一对。
3. **急停**：独立成组，不和其他键排在同一个按钮行里；外围一圈斜纹警示带（`--hazard`），周围留 24px 以上空档。急停不设禁用态，不藏在菜单里。
4. **互锁**：双态切换器 `.interlock` 用单选结构，两个状态在结构上就只能开一个（自动 / 手动、投入 / 旁路）。切到「手动 / 旁路」时亮琥珀，提醒现在由人接管。
5. **状态确认**：按键按下要有行程反馈（陷进去 1–3px）；带自锁的键（启动、保持）用 `aria-pressed="true"` 点亮指示灯，让操作员看到「已经生效」。
6. **告警优先级**：最严重的一条固定在画面顶部横幅；未确认的闪，已确认的常亮，已复位的退灰。告警必须带严重等级徽章、时间戳、通道编号、确认状态四样。
7. **可读距离**：三米内能读的信息最小 12px；主读数 36px 起，关键测点 44–56px。读数嵌在凹槽仪器窗里，靠更深的底色和内阴影压住反光。
8. **焦点**：键盘和遥控器操作时一律 2px 冷青焦点框，离开元素 2px；隐藏的原生单选 / 勾选框把焦点框转给可见的键面。
9. **安全色的边界**：红色只表示停机、联锁故障、急停，不做促销、强调或装饰；绿色只表示运行和在线，不表示「已选中」（选中用冷青）。
10. **对色弱友好**：灯永远配文字；不同状态在形状上也不同（实心亮、灰点、空圈、闪烁）。

## 组件

**底子与面板** `<body class="hmi">` 铺底色和字体；`.panel`（`.panel-head` `.panel-title` `.panel-body` `.panel-foot`，`[data-theme]` 自己铺底色和字色）；凹槽仪器窗 `.window`；拉丝面板 `.bezel`（四角配 `.screw .screw-tl` 等螺丝）；刻度尺 `.ticks`。
- 用：任何一块带 `data-theme` 的区域会自己换成那套主题的底色和字色，可以嵌在页面里做局部分区。
- 别：在面板外面再加大投影做层次；凹凸只靠内阴影。

**文字与图标** `.label`（全大写小标签）`.num` `.mono` `.unit` `.muted` `.h1` `.h2` `.h3` `.kv`（键值对）；图标 `.ico`（`.ico-sm` `.ico-lg`），全部内联 SVG。
- 用：标签、单位、时间戳用 `.label` / `.mono`，不要自己写别的字号。
- 别：把单位写得和数字一样大；图标不带 `aria-hidden` 或按钮不带 `aria-label`。

**状态灯** `.lamp` + `is-on` `is-run` `is-ctrl` `is-warn` `is-danger` `is-idle` `is-off` `is-blink`，尺寸 `.lamp-sm` 8 · 默认 10 · `.lamp-lg` 14 · `.lamp-xl` 22。
- 用：灯和文字永远成对出现；`is-blink` 只给未确认的故障。
- 别：只放一排没有文字的灯；让正常运行的灯闪。

**读数** `.readout`（默认 44px）`.readout-sm` 36 · `.readout-lg` 56；状态色 `is-ok` `is-warn` `is-danger` `is-ctrl`；嵌进 `.window.slot` 里。
- 用：单位用 `<span class="unit">` 做角标；同一测点小数位数固定。
- 别：读数区换行；用非等宽数字；把单位放进数字中间。

**遥测读数卡** `.gauge`（`is-warn` `is-danger`）里依次是 `.gauge-head`（`.gauge-title` `.gauge-code` + 灯）→ `.gauge-value`（`.readout` + `.gauge-set` 设定 / 限值）→ `.range` 安全阈值区间条 → `.range-scale` → `.spark` 趋势微折线 → `.gauge-foot`（最低 / 最高 / 趋势）。
- `.range` 用四个变量定位：`--lo` `--hi` 安全区间（绿带），`--sp` 设定点（青线），`--v` 当前值（朝下的箭头），都写百分数，例如 `style="--lo: 20%; --hi: 70.8%; --sp: 54.2%; --v: 52%"`。
- 用：一屏 3–4 张并排；超限时整张卡加 `is-warn` / `is-danger`，读数、箭头、边框、灯一起换色。
- 别：把量程画得和实际不符；在卡里塞第二个测点。

**分段 LED 柱状刻度表** `.ledbar` 里每段是一个 `<i>`：点亮的加 `.on`，落在琥珀区的加 `.on.warn`，落在红区的加 `.on.danger`；细条 `.ledbar.thin`，竖向 `.ledbar-v`；下方 `.ledbar-scale` 标刻度。整根柱写 `role="img"` 和 `aria-label`。
- 用：一根柱子固定分三段阈值（例如 20 段 = 12 绿 / 5 琥珀 / 3 红），全站一致；读数和柱子并排，读数随最高一段点亮颜色变色。
- 别：每根柱子用不同的分段比例；只画柱子不给数值。

**徽章** `.badge` + `.badge-ok` `.badge-warn` `.badge-danger` `.badge-ctrl`，实底只有 `.badge-solid`（琥珀 + 黑字）。
- 用：徽章只表达状态，不做成能点的样子。
- 别：小字放在红色实底上（3.8:1）。

**按键** `.btn` 默认是钢键 48px；`.btn-start` 冷青启动键 · `.btn-warn` 琥珀键（手动接管，一屏最多一个）· `.btn-ghost` 文字键 · `.btn-danger` 红描边（只在确认框里）· `.btn-icon` 方形图标键（必须写 `aria-label`）；尺寸 `.btn-sm` 40 · 默认 48 · `.btn-lg` 56；自锁键里放 `<span class="btn-led">` 并用 `aria-pressed="true"` 点亮；禁用写 `disabled` 或 `aria-disabled="true"`。
- 用：文案动词开头、说清结果（「启动」「写入设定点」「确认」）；按下去要有行程。
- 别：一排三个实色键；胶囊形按键；把启动和停止紧贴着排。

**急停** `.estop-unit` > `.estop-wrap`（斜纹警示圈）> `button.estop`（72px 红色蘑菇头，白字 + 警示图标）+ `.estop-label`。
- 用：单独放，周围留空；永远在操作员顺手的位置。
- 别：给急停加禁用态；在它旁边放常规键。

**双态互锁切换器** `.interlock`（`role="radiogroup"`）里是成对的 `<input type="radio">` + `<label for>`；第二档的标签加 `.is-manual`，选中时亮琥珀。**档位选择器** `.selector` 是三档位版，档位之间有卡点。
- 用：自动 / 手动、联锁投入 / 旁路、就地 / 远程 / 检修这类「只能选一个」的状态。
- 别：用两个各自独立的开关拼成互锁。

**步进微调器与拨动开关** `.stepper` = `−` 键 + `.stepper-val`（数值 + 单位）+ `+` 键，`is-warn` 时数值变琥珀；`.toggle` 用 `<label>` 包住 `<input type="checkbox">` + `<i>` + 文字。
- 用：步进键 48 × 48；数值固定小数位数并带单位角标。
- 别：把步进键做小到 32px；让数值可被误触选中。

**告警横幅与列表** 顶置 `.banner`（默认红）`.banner-warn`：`.banner-icon` + 严重等级徽章 + `.banner-code` + `.banner-title` + `.banner-meta`（时间 · 通道 · 确认人）+ `.banner-actions`。列表 `.alarms > .alarm`，按严重等级加 `.alarm-crit` `.alarm-warn` `.alarm-info`，按处理状态加 `is-ack` `is-cleared`；一行里是灯、徽章、`.alarm-time`、`.alarm-code`、`.alarm-ch`、`.alarm-text`、`.alarm-state` 和操作键。
- 用：按时间倒序；每条都有等级、时间、通道、确认状态；未确认的灯闪。
- 别：一次弹三条横幅；把已复位的告警继续标红。

**状态灯阵** `.lampgrid > .lampcell`（`.lampcell-head` 灯 + 编号、`.lampcell-name`、`.lampcell-reading`），整格随状态加 `is-warn` / `is-danger`。
- 用：一格一台设备，灯旁边跟文字状态和读数；四列或两列。
- 别：只放灯不放文字；用颜色区分「待机」和「离线」（一个是灰点，一个是空圈）。

**通道参数表** `.table-wrap > table.table`：`caption` 写表名，数字列 `.num` 右对齐，单位用 `.unit`，量程用 `.mono`，状态列放徽章或 `.ledbar.thin`，要标出的行 `tr.is-warn`；表下 `.table-note` 写说明。
- 用：表头 40px、行 52px；一列一种单位，单位写在表头或单独一列。
- 别：数字左对齐或居中；一个单元格里混两种单位。

**表单** `.field`（标签在上、说明在下）+ `.input` `.select` `.textarea`；带单位的输入框用 `.input-group` + `.input-suffix`；下拉用 `.select-wrap` 放箭头图标；出错写 `aria-invalid="true"`、输入框加 `.is-error`、`.hint.is-error` 写清可设范围，正确用 `.is-ok`；`.check` / `.radio` 是方形自锁键（选中 = 整块点亮，勾选框画勾，单选画实心点），`.toggle` 是拨动开关；多列用 `.field-grid`，跨列加 `.span-2`。
- 用：输入框 16px（手机上不触发自动放大）、48px 高；`<form>` 不写提交地址。
- 别：只用占位字当标签；一个表单里混用两种控件高度；出错只变红不写原因。

**提示、轻提示、确认框、空状态、进度** `.notice`（默认冷青）+ `.notice-success` `.notice-warning` `.notice-danger`；`.toast`（`.toast-danger`）；`.dialog-scrim > .dialog`（`.dialog-head` `.dialog-body` `.dialog-foot`，宽 480）；`.empty`（`.empty-art` + `.empty-title` + `.empty-text` + 一个按键）；`.progress`（`style="--p: 72%"`，`is-warn` `is-ok`）。
- 用：确认框标题是一个问题，按键写后果（「确认下发」而不是「确定」）；危险按键放右边但不设成默认焦点；空状态说清为什么空、下一步去哪。
- 别：用轻提示报要处理的错误；确认框里放长表单；空状态只写「暂无数据」。

**导航** `.appbar`（`.brand` + `.brand-mark`、`.appbar-nav`、`.appbar-meta`、`.clock`）；标签页 `.tabs > .tab`（`aria-selected="true"`）。
- 用：顶栏放系统状态灯、站点名、班次和时钟；标签页用于切画面。
- 别：顶栏里放超过九个入口；把告警数只写在图标上。

## 主题

- 深钢暗黑（默认，也可写 `data-theme="dark"`）：控制室、夜间值班、暗光车间。
- 户外强光（`data-theme="light"`）：露天设备面板、白天强光。深字、粗边、颜色压深；LED 和柱条保留亮色填充。
- 给 `<html>` 或任何一块加 `data-theme`，同一套变量换值，组件不用改。网页要跟随系统时，把 `[data-theme="dark"]` 换成 `@media (prefers-color-scheme: dark) { :root { … } }`。
- 图表和示意图只用变量画，两套主题下都不用重画。

## 适合 / 不适合

- 适合：工业 HMI 触摸屏、精密仪器仪表、能源集控中心和调度大屏、楼宇和设备面板、机房动力环境监控、实验室仪器软件。
- 不太适合：消费类营销页、内容阅读产品、儿童产品——它会显得太硬、太克制。

## In English

Anvil is built for control rooms and shop floors. Forged-steel dark surfaces (`#0D1116` page, `#151B22` panels, `#090C10` recessed instrument windows) with machined aluminium edges and 16.8:1 body text. Colour means safety and nothing else: green `#22C55E` running, cyan `#0EA5E9` control and setpoints, amber `#F59E0B` warnings and manual override (always with black text, 8.8:1), red `#EF4444` trips, interlocks and the e-stop. Every status pairs a lamp with a word and a shape, so colour is never the only cue. Keys are 48px by default and 56px for critical actions, taps are spaced 12px apart, and the 72px e-stop sits alone inside a hazard-striped ring. Readouts use DIN-style tabular numerals at 36 / 44 / 56px with small unit tags; LED bar meters split into fixed green / amber / red zones; interlock toggles are radio groups so two states can never be on at once; alarms always carry severity, time, channel and acknowledgement state. Corners are 2 / 4px, relief comes from inset shadows, and there are no glows or purple. Dark steel is the default; `data-theme="light"` gives a high-contrast sunlight theme where every text colour still clears 4.5:1.
