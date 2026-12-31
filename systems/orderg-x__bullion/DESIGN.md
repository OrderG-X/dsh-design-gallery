# 衡金 Bullion

给私人财富管理、机构资产配置、专业记账理财和严肃财务报告用的设计系统：象牙纸、洁白账簿卡、深松墨绿，一点哑光古铜金。宋体管标题和资产总额，黑体管界面，数字一律等宽齐线、右对齐、不换行；涨跌一定带方向三角和正负号。安静、可信，像一本算得平的账。
A restrained finance system for wealth management, asset allocation, bookkeeping and serious reporting: ivory paper, white ledger cards, deep pine green and a touch of matte gold. Song serif for headlines and totals, a clean sans for the interface, tabular lining numerals that are right-aligned and never wrap, and gains or losses that always carry a triangle and a sign. Calm and trustworthy, like a ledger that balances.

文件：`tokens.css`（设计变量，象牙、深夜交易厅两套主题）、`components.css`（组件类，全部取变量）、`components.html`（样张）。新设计里先 link `tokens.css`，再 link `components.css`；给 `body` 加 `class="ledger"`，页面就铺上象牙纸和默认字体。所有机构、产品、人名、数字都是虚构的。

## 适合做什么 / 别拿它做什么

适合需要算回每一笔的账单、持仓明细和季度报告。别用来做高频交易盘口或理财促销，前者要更紧的实时更新，后者容易让收益数字盖过风险说明。

- 适合：私人财富和资产管理的客户台、机构持仓与对账后台、专业记账和预算工具、季报年报和说明书、需要密排数字的报表页。
- 不太适合：面向大众的促销页、娱乐和社交产品、给儿童看的产品——会显得太严肃。

## 三种现成的页面排法

- 季度对账单。左侧 32% 放期末余额和收支，右侧 68% 用 `.tbl` 列日期、摘要、发生额、余额。手机先看余额再看流水，摘要可换行，金额始终一行。
- 持仓核对。上方四分之一放组合名、估值时点和总市值，下方按市值排序，名称占表宽三成。手机把代码并入名称，份额和估值日移进展开行。
- 费用登记表单。单页居中，宽度不超过 760px，第一行突出本次金额，下方两列等宽排费用类别和入账日期。手机合成一列，保存按钮紧跟最后一个字段。

## 容易做俗的地方

对账单可用约三分之一宽的松绿栏汇总余额，其他页面沿用下文纸面比例。把古铜金留给结算线，别拿来写小号金额。流水正负号表示资金方向，行情三角表示涨跌，两者不要混用。核对期初加净额是否等于期末，别对余额列求和。

页尾按用途展开组件示例。复制时保留组件结构和状态属性，去掉仅用于静态展示的 `inert`，再接入实际操作。

## 原则

1. **数字神圣不可侵犯**。金额、净值、收益率、占比一律 `tabular-nums lining-nums`，右对齐，不换行，不加字距，不省小数位。小数点对成一列，竖着能比大小。
2. **纸、墨、金，三样就好**。象牙纸做底，洁白账簿卡放数据，深松墨绿说话，古铜金只做层级徽章、重要规则线和印签。一屏九成是纸和卡。
3. **线是硬的，角是方的**。1px 浅石线分行，2px 墨绿规则线开表头和收合计，合计下面一道双线。圆角只有 2px 和 4px，卡片不投影。
4. **涨跌不说暗语**。红绿之外必须有方向三角和正负号；红涨绿跌（默认）和国际的绿涨红跌只差四个变量。
5. **克制即尊贵**。不用渐变、不用大面积金、不用胶囊按钮。尊贵来自对齐、留白和前后一致的数。

## 颜色

对比度按 WCAG 算，全部是实测量出来的值。小字（小于 18px 粗体或 24px 常规）要 4.5:1 以上，线条和图形要 3:1 以上。

### 象牙（默认主题）

| 角色 | 变量 | 值 | 对比度与用法 |
| --- | --- | --- | --- |
| 象牙纸 · 页面背景 | `--color-bg` | `#F7F6F2` | 松墨字对纸 15.7:1；不用纯白做底 |
| 账簿卡 · 表面 | `--color-surface` | `#FFFFFF` | 对墨 17.0:1；卡片、表格、弹层 |
| 淡亚麻 · 次表面 | `--color-surface-2` | `#EFECE4` | 对墨 14.4:1；表头、分组、只读输入框 |
| 松墨 · 正文 | `--color-text` | `#121F1A` | 对纸 15.7:1，对淡亚麻 14.4:1 |
| 石灰绿灰 · 次要 | `--color-muted` | `#5F6B63` | 对纸 5.2:1，对卡 5.6:1，对淡亚麻 4.7:1，别再浅 |
| 浅石线 | `--color-line` | `#DDD8CC` | 装饰线（对卡 1.4:1），不单独承担信息 |
| 控件边 | `--color-line-strong` | `#7A827A` | 对卡 4.0:1，对淡亚麻 3.4:1；输入框、勾选框 |
| 规则线 | `--color-rule` | `#0F2E26` | 表头 2px 顶线、合计线、栏目开线 |
| 深松墨绿 · 主色 | `--color-primary` | `#0F2E26` | 对纸 13.5:1；主按钮、选中、当前项 |
| 墨绿悬停 | `--color-primary-hover` | `#184237` | 象牙字对它 10.4:1 |
| 墨绿浅底 | `--color-primary-soft` | `#E3EAE5` | 墨字 13.9:1；选中行、当前导航 |
| 墨绿上的字 | `--color-primary-ink` | `#F7F6F2` | 对墨绿 13.5:1 |
| 哑光古铜金 · 点缀 | `--color-accent` | `#9A7432` | 对纸 4.0:1，对墨绿 3.4:1；只做线和图形 |
| 金字 | `--color-accent-deep` | `#7A5A1E` | 对纸 5.9:1，对金浅底 5.4:1；金色的文字都用它 |
| 金浅底 | `--color-accent-soft` | `#F3EBD9` | 金字对它 5.4:1；尊享标识、金级徽章 |
| 金上的字 | `--color-accent-ink` | `#121F1A` | 对金 4.0:1；只给大字和印签 |
| 松绿 · 成功 | `--color-success` | `#1B6B47` | 对纸 6.0:1，对浅底 5.5:1 |
| 琥珀 · 提醒 | `--color-warning` | `#8A5A0B` | 对纸 5.5:1，对浅底 5.1:1 |
| 琥珀块 | `--color-warning-fill` | `#BF7F0F` | 对卡 3.4:1；点、进度条，不放字 |
| 绛红 · 错误 | `--color-danger` | `#A5232E` | 对纸 6.7:1，对浅底 6.0:1；白字对它 7.3:1 |
| 靛蓝 · 通知 | `--color-info` | `#2B5486` | 对纸 7.2:1 |
| 涨 · 朱红 | `--color-gain` | `#B3262A` | 对卡 6.5:1，对浅底 5.4:1 |
| 跌 · 翠绿 | `--color-loss` | `#1E6F47` | 对卡 6.1:1，对浅底 5.2:1 |
| 反色底 | `--color-inverse` | `#0F2E26` | 象牙字 13.5:1；轻提示、浮动提示 |
| 焦点 | `--color-focus` | `#0F2E26` | 2px 描边，离开元素 2px |

- **墨分五色** `--ink-1` 到 `--ink-5`（`#E9E5DB` `#CFC9BA` `#A39C8C` `#5C665F` `#121F1A`）给占位图、骨架屏、灰阶图表；换主题时五级跟着反过来。
- **图表六色** `--chart-1` 到 `--chart-6`（`#0F2E26` `#3F7D63` `#9A7432` `#5B7285` `#9A5B45` `#74556B`）是类别色，对象牙纸都在 3:1 以上。第一条线用 chart-1，对比线用 chart-3。
- **状态一律浅底 + 同色深字**，每个配对都在 4.5:1 以上。错误用绛红，并且一定配图标和一句说明。
- 大约的用量：纸和卡 90%，墨绿 7%，线和淡亚麻 2%，金 1%。

### 涨跌色：两种习惯

涨跌只用四个变量：`--color-up`、`--color-up-soft`、`--color-down`、`--color-down-soft`。

- 默认（不写任何属性）是境内习惯，**红涨绿跌**：`--color-up` 指向 `--color-gain`，`--color-down` 指向 `--color-loss`。
- 给 `html` 或任何一块加 `data-market="intl"` 就是国际习惯，**绿涨红跌**：两组指向对调，组件一行不用改。
- 平盘用 `--color-flat`（和次要文字同一个灰）加一道短横。
- 无论哪种习惯，三角和正负号都跟着变：涨是上三角加正号，跌是下三角加负号。颜色只是第三重保险。

### 深夜交易厅（`data-theme="dark"`）

深墨绿炭底，柔金和银灰的字，不用纯黑纯白。

| 角色 | 值 | 对比度 |
| --- | --- | --- |
| 页面背景 | `#0B1311` | 柔金白字对底 14.6:1 |
| 账簿卡 | `#111B18` | 13.6:1 |
| 淡亚麻 | `#17241F` | 12.4:1 |
| 柔金白 · 正文 | `#E9E2D3` | 对底 14.6:1 |
| 银灰 · 次要 | `#A2ADA6` | 对底 8.1:1，对卡 7.6:1 |
| 浅石线 | `#243430` | 装饰线 |
| 控件边 | `#62736B` | 对卡 3.5:1 |
| 规则线 | `#C4BDA9` | 对卡 9.4:1 |
| 象牙 · 主色 | `#E9E2D3` | 对底 14.6:1；墨字对它 14.6:1 |
| 古铜金 | `#C9A45C` | 对底 8.0:1 |
| 柔金字 | `#E0C486` | 对底 11.1:1 |
| 涨 | `#F27C78` | 对卡 6.6:1，对浅底 5.8:1 |
| 跌 | `#6FC79A` | 对卡 8.6:1，对浅底 7.5:1 |
| 绛红 | `#F08A93` | 对底 7.9:1 |
| 琥珀 | `#E0B25A` | 对底 9.6:1 |
| 松绿 | `#7CC3A0` | 对底 9.1:1 |

深夜里最低的一对是涨色对浅底 5.8:1，全部过 4.5:1。

## 字体

- 衬线 `--font-serif`：页面标题、单据名、资产总额。拉丁字母先走 Iowan Old Style / Palatino / Cambria / Charter，中文落到宋体。只用 400 和 700 两档。没有用 Georgia 这类旧式数字的字体，排出来的数字都是齐线的。
- 黑体 `--font-sans`：表格、标签、按钮、工具条、说明。系统界面字体，中文落到苹方 / 鸿蒙黑体 / MiSans / 微软雅黑。400 / 500 / 600 三档，不用 700。
- 等宽 `--font-mono`：单号、席位编号、审计追踪号。SF Mono / Menlo / Consolas。只用来标识，不用来排金额。
- 字号阶梯（px）：2xs 11 · xs 12 · sm 13 · md 14（界面、表格、按钮）· lg 16（输入框、卡片标题）· xl 18 · 2xl 22 · 3xl 28 · 4xl 36（资产总额）· 5xl 48 · 6xl 60。
- 行高：资产总额和大标题 1.15，标题 1.3，界面和表格 1.45，正文 1.6，免责声明 1.8。
- 版心 `--container` 1200，左右各留 40；一行说明文字不超过 40em。
- 中文细节：不用斜体；引号用「」；中文和数字之间留一个空格；日期写成 2026-12-04。

## 数字规范

- 给数字加 `.num`：等宽齐线、不换行、不加字距。表格里的数字列头和单元格加 `.num`，自动右对齐。
- 金额写全币种符号和两位小数；收益率、占比保留两位小数；净值保留四位。
- 涨跌写成「三角 + 正负号 + 数字」：`+3.42%` 配上三角，`-0.86%` 配下三角，`0.00%` 配短横。
- 禁止：把一个金额从中间折行；用旧式数字；省掉小数位只为对齐；给数字加字距或者居中。
- 不在表格里的数字也贴右缘：总览卡的资产总额、指标行、指标块、对账摘要，数值一律右对齐，标签留在左边。指标行是「标签 + 点线 + 数值」，像账本里的一行。

## 间距、线、圆角、阴影

- 间距 4px 起步：`--space-1` 4 · `-2` 8 · `-3` 12 · `-4` 16 · `-5` 24 · `-6` 32 · `-7` 48 · `-8` 64 · `-9` 96。表格里 12 / 16，卡片内 20 / 24，栏目之间 96。
- 线：`hr.rule` 1px 细线 · `hr.rule-mid` 2px 规则线 · `hr.rule-double`（上 2 下 1，收合计和报头）· `hr.rule-gold` 2px 金线，一屏最多一道。
- 行高：`--row-compact` 32（密表）· `--row` 44（默认）· `--row-loose` 56（触控）。
- 控件高：`--control-sm` 32 · `-md` 36 · `-lg` 44。
- 圆角：`--radius-sm` 2（按钮、输入框、标签、表格）· `-md` 4（卡片、面板、弹窗）· `-xl` 6（只给抽屉和大图容器）· `-full`（只给涨跌胶囊、风险胶囊、开关、头像）。
- 阴影：卡片不用。`--shadow-sm` 给浮起的分段，`--shadow-md` 给菜单和轻提示，`--shadow-lg` 给弹窗。
- 动效：`--dur-fast` 120ms、`--dur` 180ms，不弹不跳；系统开了「减少动态效果」时为 0。

## 组件

**底子** `.ledger`（纸色 + 默认字体，给 body）`.rule` `.rule-mid` `.rule-double` `.rule-gold`；印记 `.seal`（`.seal-sm` `.seal-lg`）是墨绿方块加一道金色内框，放「衡」、品牌、单据名、落款；印签章 `.stamp` 是圆形金色印章（内联 svg），微微歪 8 度，只盖在复核、授权过的凭证上，一页最多两枚。

**版面** `.wrap`（版心）`.stack` `.row` `.row-between` `.grow` `.grid-2` `.grid-3` `.grid-4` `.split`（侧栏 4 栏 + 正文 8 栏）`.num` `.mono` `.muted`。

**卡片与指标块** `.card`（白底、1px 浅石线、4px 圆角、无阴影）+ `.card-head`（`.card-title` 衬线标题、`.card-sub`）`.card-body` `.card-foot`；`.card-gold` 顶上一道 2px 金线（尊享卡）；`.card-quiet` 淡亚麻底；`.card-inverse` 墨绿底。指标块 `.stat`：`.stat-label` 小标签 + `.stat-value` 衬线大数字 + `.stat-sub` 一行涨跌。
- 用：一页里卡片样式不超过两种；指标块一排最多四个。
- 别：套框（卡片里再套带边框的卡片）、给卡片加阴影。

**资产总览** `.card > .overview`：`.overview-main`（栏目眉 + `.overview-total` 衬线 36px 资产总额 + `.overview-delta` + `.overview-kpis` 四个指标行，标签在左、点线引到右边的数值）· `.overview-chart` 净值走势 · `.overview-foot` 配置占比条和图例。窄的地方用 `.overview.is-compact` 排成一列。
- 用：总额旁边紧跟涨跌胶囊；指标不超过四个。
- 别：饼图、环形图、3D 图表；总览里塞十几项指标。

**图表** 全是内联 svg：`.chart` 走势图（`.chart-grid` 网格、`.chart-label` 刻度、`.chart-area` 面积、`.chart-line` 主线、`.chart-bench` 虚线基准、`.chart-dot` 关键点、`.chart-tip` 提示框）· `.bars` 月度收益柱（高度写在 `style="--h:43"`，跌加 `.is-down`）· `.spark` 迷你走势。配置占比条 `.alloc`（每段 `style="--w:46"`，颜色用 `.c1` 到 `.c6`）+ `.legend` 图例（`.is-list` 带金额的竖排）。
- 用：刻度、单位、日期一个不少；对比线用虚线；第一条线用 chart-1。
- 别：不给刻度的裸线；颜色超过六种；把图例和条的顺序弄反。

**持仓明细表** `.tbl-wrap > .tbl`。表头两行：第一行 `rowspan` 的列名靠底对齐，分组名用 `th.tbl-group`（金色小字）；表头上 2px 墨绿规则线、下 1px；`tfoot` 合计行上面 1px、下面双线。数字列加 `.num` 右对齐；`th[aria-sort]` 自带排序三角。行状态：`tr.is-hover` 停住 · `.is-selected` 选中（墨绿浅底 + 左侧 3px 线）· `.is-marked` 留意（淡金底 + 左侧金线，待复核的异动）· `.is-muted` 已平仓 · `.is-subtotal` 小计。密度：`.tbl-compact` 32px 行高 · 默认 44px · `.tbl-loose` 56px。`.tbl-lines` 列组之间加竖线；`.tbl-zebra` 斑马纹只在打印件里用。表下用 `.tbl-note` 写口径。
- 用：先排名称，再排数字；列多就分两行表头、按组加竖线；合计行加粗、加线。
- 别：圆角表格、单元格阴影；一格里塞三个以上的数字；把涨跌只染成红绿。

**涨跌胶囊** `.delta` + `.is-up` / `.is-down` / `.is-flat`（三个状态必须写一个，不写就是没有方向的平盘样式）；`.delta-plain` 只要字和三角；`.delta-lg` 大一号。正负号写在文字里，三角用 css 画。
- 用：表格、指标块、走势提示框里都用它。
- 别：单独用颜色；用字符 ▲ ▼（各字体大小不一，对不齐）。

**标签、角标、层级徽章** `.tag`（淡亚麻底）+ `.tag-outline` `.tag-solid` `.tag-gold`（淡金底、金字、金线：尊享标识）`.tag-success` `.tag-warning` `.tag-danger` `.tag-info` `.tag-sm`；角标 `.badge`（绛红）`.badge-quiet`；状态点 `.dot` + `.dot-success` 等；层级徽章 `.tier` + `.tier-gold` `.tier-silver`，小菱形加等级名。
- 用：层级只有金、银、标准三档。
- 别：把标签做成能点的样子；一屏超过两处「尊享」。

**凭证与对账** `.voucher`：`.voucher-head`（栏目眉 + 衬线单据名 + 等宽单号）· `.voucher-meta`（记账日期、币种、划出划入账户，四栏，窄处用 `.is-3` / `.is-2`）· `.voucher-body` 借贷分录表 · `.voucher-perf` 骑缝线 · `.voucher-foot` 落款（`.sign-row > .sign`，`.sign-plain` 印刷版、`.sign-line` 划线版）和 `.stamp`。对账摘要 `.statement`（四格，`.is-final` 期末那格加金线；`.is-2` 两行）；对账流水 `.rows`（日期、摘要、金额、余额）。
- 用：单号用等宽字体；借贷对得上才落印签；账户一律打码只留后四位。
- 别：手写体排金额；没有单号和日期的凭证；印签章盖在文字上。

**风险等级** 五格刻度 `.risk-scale > .risk-level`（`.is-low` R1–R2 · `.is-mid` R3 · `.is-high` R4–R5，当前等级加 `.is-active`）；带指针的刻度条 `.risk-gauge`（`style="--lv:4"`）；表格里用的胶囊 `.risk-tag`（`<b>R3</b>中风险`）。
- 用：等级永远写成「R + 数字 + 名称」三段。
- 别：发明第六档；只用颜色不写名称。

**提示横幅** `.notice`（墨绿左线）+ `.notice-gold`（金线：合规提示）`.notice-success` `.notice-warning`（琥珀底：临近上限）`.notice-danger`（绛红底：驳回）`.notice-info`；里面是图标、`.notice-title`、`.notice-text`、可选 `.notice-action`。轻提示 `.toast`（墨绿底象牙字，3 秒消失）；浮动提示 `.tip`。
- 用：一句话说清是什么、要做什么；能操作的给一个动作。
- 别：用金色表示警告；一屏五六个横幅；用轻提示报要处理的错误。

**流程时间轴** `.flow > .flow-step`（`.flow-dot` 圆点、`.flow-head` 标题和 `.flow-meta` 角色时间、`.flow-body` 意见面板、`.flow-actions` 动作）；状态 `is-done` `is-current` `is-rejected` `is-pending`。横向审批链 `.flow-h`。审计流水 `.audit`（时间、人、动作、追踪号）。
- 用：每一步写清角色、名字、时间；当前一步直接给动作。
- 别：五个步骤做成一样的圆点；退回后抹掉之前的记录。

**按钮** `.btn`（墨绿实心）`.btn-secondary`（描边）`.btn-ghost`（文字）`.btn-accent`（金边金字，尊享通道，一屏一个）`.btn-danger`（绛红；加 `.btn-secondary` 是描边版）`.btn-link`（文字链）；尺寸 `.btn-sm` 32 · 默认 36 · `.btn-lg` 44；`.btn-icon` 方形图标按钮（必须写 `aria-label`）；`.btn-group` 按钮组；`.btn-block`。禁用写 `disabled` 或 `aria-disabled="true"`。
- 用：一块区域一个实心按钮；文案动词开头、说清结果。
- 别：胶囊按钮、渐变、阴影；一排三个实心按钮。

**表单** `.field` 包住 `.label`（`.opt` 写「选填」）+ 控件 + `.hint`（`.is-error` / `.is-ok`）；`.form-grid` 两栏表单（`.is-full` 占满）。控件 `.input` `.select` `.select-wrap` `.textarea`（`.input-sm` `.input-lg`）；只读 `[readonly]` 淡亚麻底（系统算出来的值）；出错写 `aria-invalid="true"`。带单位的 `.affix`；带前置图标的 `.input-wrap`；币种 + 金额 + 按钮的 `.input-group`。勾选、单选、开关 `.check` `.radio` `.switch` 用 `label` 包住 `input`；分段控件 `.segmented > .segment`（单选组，不用脚本）。
- 用：标签在上、说明在下；金额带币种、右对齐、两位小数。
- 别：用占位字当标签；只用红框表示出错；金额用带上下箭头的数字框。

**导航** 顶栏 `.topbar`（`.brand` 品牌印记 + 名字、`.topbar-nav` 当前项 `aria-current`、`.acct` 账户切换）；标签页 `.tabs > .tab`（当前项下面 2px 墨绿线）；`.breadcrumb`；`.pagination > .page`；侧栏 `.sidenav`（当前项墨绿浅底 + 左侧竖线）。
- 用：导航上最多七个栏目；数字用 `.num`。
- 别：用金色标当前项；胶囊形导航。

**弹窗、空状态、进度** `.dialog-scrim > .dialog`（标题是一个问题，`.dialog-foot` 按钮写后果）；空状态 `.empty`（线描图标 + `.empty-title` + `.empty-text` + 一个按钮）；进度条 `.progress`（`style="--p:68"`，`.progress-gold` 金线，`.is-over` 超限变绛红）；骨架屏 `.sk`。
- 用：危险按钮放右边，不设成默认焦点；空状态说清为什么空、下一步去哪。
- 别：弹窗里放长表单；空状态只写「暂无数据」；加载时转圈圈。

**报告正文** 给季报、年报、说明书的文字区套 `.report`，里面直接写 `p` `h2` `h3` `ul` `table`，不用逐个加类。

## 主题

- 象牙（默认）：写在 `:root`。也可以写 `data-theme="light"`，用来在深色里嵌一块浅色。
- 深夜交易厅 `data-theme="dark"`：深墨绿炭底 `#0B1311`、柔金白字 `#E9E2D3`（14.6:1）、银灰次要字 `#A2ADA6`（8.1:1）。主按钮反过来用象牙色，墨字对它 14.6:1；金调亮到 `#C9A45C`，仍然只做线和徽章；焦点框用金色，更看得见。
- 给 `html` 或任何一块加 `data-theme`，同一套变量换值，组件不用改；带 `data-theme` 的元素会自己铺上底色和字色。网页要跟随系统时，把 `[data-theme="dark"]` 换成 `@media (prefers-color-scheme: dark) { :root { … } }`。
- 先在象牙下调好，再切到深夜看一遍；两个主题里每个文字配对都要在 4.5:1 以上。

## In English

Bullion is a restrained finance system. Ink `#121F1A` on ivory paper `#F7F6F2` (15.7:1), white ledger cards, deep pine green `#0F2E26` as the primary (13.5:1 on paper) and matte gold `#9A7432` only for rules, tier badges and seals; gold text uses a deeper `#7A5A1E` (5.9:1). Song serif carries headlines and asset totals, a system sans carries the UI, monospace is reserved for reference codes. Every amount, NAV, return and share uses tabular lining numerals, is right-aligned and never wraps; a gain or loss always shows a triangle and a sign, so colour is never the only signal (red-up by default, `data-market="intl"` for green-up). Corners are 2px or 4px, cards have no shadows, tables open with a 2px rule and close totals with a double rule. Add `class="ledger"` to `body`, link `tokens.css` then `components.css`, and switch to the night theme with `data-theme="dark"` (`#0B1311` with soft-gold text, 14.6:1).
