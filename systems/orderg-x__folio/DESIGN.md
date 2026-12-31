# 素纸 Folio

给美术馆策展、建筑事务所官网、双语图录出版、艺术空间档期和设计年鉴用的设计系统：暖档案棉纸做底，纯白图版面放图，深墨炭黑写字，只用一种建筑陶红标编号刻度、当前展期和核心交互。宋体管展名和导语，黑体管界面和正文，等宽字体只管图版号、展览编号和尺寸。角全是直的，没有渐变，没有阴影；2px 主线开栏，1px 发丝线分行。安静、精确，像一本算得平的图录。
Folio is a Swiss-grid system for curators, architecture studios, bilingual catalogues and design annuals: warm archival paper, white plates, ink black, and one terracotta reserved for folio numbers, the current show and core actions. A Song serif carries exhibition titles and pull quotes, a system sans carries the interface and body text, monospace is reserved for plate numbers, exhibition codes and dimensions. Every corner is square, there are no gradients or shadows, a 2px rule opens each section and a 1px hairline separates rows. Calm and exact, like a catalogue whose numbers add up.

文件：`tokens.css`（设计变量，日间图录、展厅暗夜两套主题）、`components.css`（组件类，全部取变量）、`components.html`（样张）。新页面先 link `tokens.css`，再 link `components.css`；给 `body` 加 `class="folio"`，页面就铺上棉纸和默认字体。示例中的机构、档期和出版信息均虚构，首屏三幅植物图的馆藏来源见 `design.json`。

## 适合做什么 / 别拿它做什么

适合以作品为主的展览、建筑作品集和双语图录。别用来做密集选品或限时抢购。展期和图签需要独立留白。

- 适合：美术馆和艺术空间的官网与档期页、展览图录和双语出版物、建筑事务所的作品与年表页、设计年鉴和作品集、文化机构的票务与导览预约页。
- 不太适合：促销和电商页面、娱乐和社交产品、给儿童看的产品——会显得太冷静、太讲究。

## 三种现成的页面排法

- 展览入口。三成放展名和起止日期，七成放图版，选中作品占图墙约七成。手机展期靠右，图墙转入下一行，保留相邻图版供切换。
- 单件图录。十二栏里八栏显示未裁切作品，四栏放双语名、材料和尺寸。作品最醒目。手机先完整图再图签，细部另起一图并标明局部。
- 档期与项目年表。顶部六分之一固定当前展览或项目，其下日期占两栏，名称和地点占七栏，状态及导览入口占三栏。手机按年分组，地点并到名称下方。

## 容易做俗的地方

只在作品有编号时排编号。展期数字可放大，别让陶红漫到作品底色。局部展示需要明说，图签里的全作尺寸不能借给裁切图。

页尾按用途展开组件示例。复制时保留组件结构和状态属性，去掉仅用于静态展示的 `inert`，再接入实际操作。

## 原则

1. **网格先于装饰**。12 栏、16px 栏距、48px 页边、8px 基线。每样东西先落到格线上，再谈好不好看。
2. **字有三种职务**。宋体（衬线）只管展名、卷标、导语、书名；黑体管界面和正文；等宽字体只管编号和尺寸。互相不替班。
3. **线分粗细，角不留圆**。2px 主线开栏、收合计、压报头，1px 发丝线分行。圆角是 0，没有阴影，也没有渐变。
4. **陶红只做三件事**。编号刻度、当前展期、核心交互（预约、购票、焦点框）。一屏里陶红不超过 5%，其余一律是墨。
5. **数字要对得上**。档期天数由日期算出来，页数、印数、票价的合计都要算得平；日期一律写成 2026-12-06。
6. **留白就是展墙**。图版四周留 24px 内衬，分节之间留 96px。挤了就分页，不缩字，也不缩内衬。

## 颜色

对比度按 WCAG 公式实算，全部是量出来的值。小字（小于 24px 常规或 18.66px 粗体）要 4.5:1 以上，控件边和图形要 3:1 以上，装饰线不单独承担信息。

### 日间图录（默认主题）

| 角色 | 变量 | 值 | 对比度与用法 |
| --- | --- | --- | --- |
| 棉纸 · 页面背景 | `--color-bg` | `#F5F2EB` | 墨字对它 16.47:1；不用纯白做底 |
| 图版面 · 表面 | `--color-surface` | `#FCFBF8` | 对墨 17.79:1；画框、表格、版权页、弹层 |
| 次表面 | `--color-surface-2` | `#ECE7DB` | 次级字对它 6.18:1；表头、分组、只读输入框 |
| 墨 · 正文 | `--color-text` | `#151412` | 对棉纸 16.47:1，对图版面 17.79:1，对次表面 14.92:1 |
| 石板灰 · 次要 | `--color-muted` | `#57534E` | 对棉纸 6.82:1，对图版面 7.37:1，对次表面 6.18:1，对陶红浅底 6.12:1，别再浅 |
| 发丝线 | `--color-line` | `#D6D0C4` | 装饰线（对棉纸 1.37:1），不单独承担信息 |
| 控件边 | `--color-line-strong` | `#857E72` | 对棉纸 3.60:1，对图版面 3.88:1，对次表面 3.26:1；输入框、勾选框、图例框 |
| 主分隔线 | `--color-rule` | `#151412` | 2px：开栏、收合计、压报头 |
| 墨 · 主色 | `--color-primary` | `#151412` | 实心按钮、选中、当前项；棉纸字对它 16.47:1 |
| 墨悬停 | `--color-primary-hover` | `#2B2824` | 棉纸字对它 13.12:1 |
| 墨浅底 | `--color-primary-soft` | `#E9E5DC` | 墨字对它 14.65:1；选中行、当前导航 |
| 墨底上的字 | `--color-primary-ink` | `#F5F2EB` | 对墨 16.47:1 |
| 建筑陶红 · 点缀 | `--color-accent` | `#A6341B` | 对棉纸 6.00:1，对图版面 6.49:1，对次表面 5.44:1，对陶红浅底 5.38:1 |
| 陶红悬停 | `--color-accent-hover` | `#8C2B15` | 图版面白字对它 8.21:1 |
| 陶红浅底 | `--color-accent-soft` | `#F3E3DC` | 陶红字对它 5.38:1；当前展期行、状态「展出中」 |
| 陶红底上的字 | `--color-accent-ink` | `#FCFBF8` | 对陶红 6.49:1；墨字压陶红只有 2.74:1，不要这么排 |
| 松绿 · 成功 | `--color-success` | `#2D6A4F` | 对棉纸 5.72:1，对浅底 5.24:1 |
| 赭黄 · 提醒 | `--color-warning` | `#855C0A` | 对棉纸 5.32:1，对浅底 4.98:1（日间文字配对里最低的一对） |
| 赭黄块 | `--color-warning-fill` | `#A9780E` | 对棉纸 3.49:1，对图版面 3.77:1；点、进度条，不放字 |
| 茜红 · 错误 | `--color-danger` | `#A51D33` | 对棉纸 6.65:1，对浅底 5.95:1 |
| 石板蓝 · 通知 | `--color-info` | `#2F5578` | 对棉纸 6.98:1，对浅底 6.37:1 |
| 反色底 | `--color-inverse` | `#151412` | 象牙字对它 16.04:1；轻提示 |
| 焦点 | `--color-focus` | `#A6341B` | 2px 描边，离开元素 2px |

- **印刷灰阶** `--ink-1` 到 `--ink-5`（`#E9E5DA` `#CFC8B9` `#A39C8C` `#6B655C` `#151412`）给图版底纹、骨架屏、导览余位条和灰度图表用；换主题时五级跟着反过来。灰阶里只有 ink-4 能放字（对棉纸 5.16:1，对图版面 5.57:1，对次表面 4.67:1），ink-3 对棉纸只有 2.44:1，只做图形。
- **状态一律浅底 + 同色深字**，并且文字、形状、颜色三重保险：只有「展出中」用陶红，「即将开幕」是墨线空心方，「布展中」是赭黄三角，「已闭展」是石板灰短横。
- 大约的用量：纸与图版面 88%，墨 8%，刻线 3%，陶红 1%。

### 展厅暗夜画册（`data-theme="dark"`）

哑光黑曜石纸做底，暗灰展台放图版，象牙白写字，陶红调柔。不用纯黑纯白。

| 角色 | 变量 | 值 | 对比度 |
| --- | --- | --- | --- |
| 黑曜石纸 · 背景 | `--color-bg` | `#141311` | 象牙字对它 16.18:1 |
| 暗灰展台 · 表面 | `--color-surface` | `#1D1B18` | 14.97:1 |
| 高展台 · 次表面 | `--color-surface-2` | `#272420` | 13.46:1 |
| 象牙白 · 正文 | `--color-text` | `#F3EFE6` | 对底 16.18:1，对展台 14.97:1 |
| 暖石板灰 · 次要 | `--color-muted` | `#B0A99C` | 对底 7.96:1，对展台 7.36:1，对高展台 6.62:1，对陶红浅底 6.55:1 |
| 发丝线 | `--color-line` | `#38342E` | 装饰线（对底 1.50:1） |
| 控件边 | `--color-line-strong` | `#857D71` | 对底 4.57:1，对展台 4.23:1，对高展台 3.80:1 |
| 主分隔线 | `--color-rule` | `#F3EFE6` | 2px |
| 象牙 · 主色 | `--color-primary` | `#F3EFE6` | 黑曜石字对它 16.18:1；暗夜里实心按钮反过来用象牙色 |
| 象牙悬停 | `--color-primary-hover` | `#FBF8F1` | 黑曜石字对它 17.51:1 |
| 象牙浅底 | `--color-primary-soft` | `#2A2723` | 象牙字对它 12.95:1 |
| 墨底上的字 | `--color-primary-ink` | `#141311` | 对象牙 16.18:1 |
| 柔陶红 · 点缀 | `--color-accent` | `#E06D53` | 对底 5.73:1，对展台 5.30:1，对高展台 4.77:1，对墨浅底 4.59:1 |
| 陶红悬停 | `--color-accent-hover` | `#EC8069` | 黑曜石字对它 6.95:1 |
| 陶红浅底 | `--color-accent-soft` | `#33211C` | 柔陶红字对它 4.71:1，组件里用到的最低一对 |
| 陶红底上的字 | `--color-accent-ink` | `#141311` | 对柔陶红 5.73:1；象牙字压柔陶红只有 2.82:1 |
| 松绿 | `--color-success` | `#8FCBA6` | 对底 9.96:1，对浅底 8.35:1 |
| 赭黄 | `--color-warning` | `#E5B86A` | 对底 10.08:1，对浅底 8.32:1 |
| 赭黄块 | `--color-warning-fill` | `#C9994A` | 对展台 6.66:1 |
| 茜红 | `--color-danger` | `#F08E9A` | 对底 7.99:1，对浅底 7.05:1 |
| 石板蓝 | `--color-info` | `#9BBBE0` | 对底 9.35:1，对浅底 8.09:1 |
| 反色底 | `--color-inverse` | `#F3EFE6` | 黑曜石字对它 16.18:1 |

- 灰阶倒过来：`#1F1D19` `#2E2A25` `#57514A` `#B0A99C` `#F3EFE6`，ink-4 就是暖石板灰（对底 7.96:1），ink-3 只做图形。
- 组件里实际用到的配对，暗夜最低的一对是柔陶红字对陶红浅底 4.71:1，全部过 4.5:1（柔陶红对象牙浅底是 4.59:1，但没有组件这样搭）。别把日间的色值抄进来：陶红 `#A6341B` 对黑曜石纸只有 2.77:1；反过来柔陶红对棉纸也只有 2.90:1。

## 字体

- 衬线 `--font-serif`：展名、卷标、导语摘句、书名、展厅号。拉丁字母先走 Didot / Bodoni 72 / Bodoni MT，再落 Georgia，中文落到宋体。只用 400 和 700 两档；斜体只给拉丁字母，中文不排斜体。
- 黑体 `--font-sans`：正文、界面、表格、按钮、图注。拉丁字母先走 Helvetica Neue，再走系统界面字体，中文落到苹方 / 鸿蒙黑体 / MiSans / 微软雅黑。400 / 500 / 600 三档，不用 700。
- 等宽 `--font-mono`：图版号、展览编号、尺寸、日期、栏目眉。SF Mono / Menlo / Consolas。只用来标识，字距 0.02em。
- 全部是系统字体，不加载字体文件。
- 字号阶梯（px）：12 · 14 · 16（正文基准）· 20 · 25 · 31 · 39 · 49 · 61 · 76。正文 16 往上每步 5 : 4（取整到整数像素），往下 14 是 7 : 8、12 是 3 : 4。没有 11、13、15，最小 12px。
- 行高写死成对：12 : 16 · 14 : 20 · 16 : 24（3 : 2）· 20 : 30（成段，单行标题用 24）· 25 : 29 · 31 : 35 · 39 : 43 · 49 : 53 · 61 : 65 · 76 : 80。25px 起的展示字行高 = 字号 + 4px；成段的字行高是字号的 1.5 倍。
- 字距：中文界面 0.01em；中文小标签 0.08em；拉丁小型大写和等宽编号 0.14em；大号衬线拉丁 −0.01em。数字不加字距。
- 版心 `--container` 1280，页边 `--margin` 48（窄屏收到 32 / 24 / 16），栏距 `--gutter` 16，一行说明文字不超过 38em（45 个汉字）。
- 中文细节：不用斜体；引号用「」，书名和展名用《》；中文和数字之间留一个空格；日期写成 2026-12-06；星期写成「周六」「周日」。

## 网格

- `.wrap` 是版心：最宽 1280，左右各留页边。
- `.grid` 是 12 栏网格，`.c-1` 到 `.c-12` 是跨几栏，`.s-2` 到 `.s-10` 是从第几栏起排。1280 宽时一栏正好 84px：1280 = 48 + 12 × 84 + 11 × 16 + 48。
- 960 以下跨 1 到 4 栏的元素各占一半宽，跨 5 栏以上的占满；640 以下全部占满。
- 间距 8 的倍数排版，所有东西落在 8px 基线上。

## 数字规范

- 给数字加 `.num`：等宽齐线、不换行、不加字距。表格里的数字列加 `.num`，右对齐。
- 尺寸带单位：210 × 280 mm、420 × 300 × 280 cm；页数写 pp.；纸张写 g/m²；金额写 ¥ 60。
- 数量用千分位：1,200 册、4,800 m²。
- 展期写全起止两天并注明含首尾；天数由日期算出来，合计要对得上。
- 禁止：给数字加字距或居中；把一个日期从中间折行；页数、印数、票价的合计各说各的。

## 间距、线、圆角、动效

- 间距 4px 起步：`--space-1` 4 · `-2` 8 · `-3` 12（半步，只给图标和行内微调）· `-4` 16 · `-5` 24 · `-6` 32 · `-7` 48 · `-8` 64 · `-9` 96 · `-10` 128。表格里 12 / 16，图版内衬 24，分节之间 96。
- 线：`hr.rule` 1px 发丝线 · `hr.rule-heavy` 2px 主线 · `hr.rule-double`（上 2 下 1，中间隔 4px，压报头、版权页和页脚）· `hr.rule-tick` 24px 陶红刻度（`.rule-tick-lg` 48px、3px 粗）。
- 控件高：`--control-sm` 32 · `-md` 40 · `-lg` 48；表格行高 `--row-compact` 32 · `--row` 48 · `--row-loose` 56。任何可点的东西不小于 `--tap-min` 24 × 24。
- 圆角：`--radius` 0，全套没有例外；`--radius-cut` 2px 只给位图图版的极微切角。
- 阴影：没有。分层只靠纸色的深浅和线。
- 动效：`--dur-fast` 120ms、`--dur` 180ms，只过渡颜色和边线，不弹不跳；系统开了「减少动态效果」时为 0。

## 组件

**底子** `.folio`（棉纸 + 默认字体，给 body）`.rule` `.rule-heavy` `.rule-double` `.rule-tick`；卷标 `.fno`（等宽编号加一道陶红刻度，`.fno-muted` 是石板灰版本）；印记 `.mark`（墨底方章，放馆名首字，`.mark-sm` `.mark-lg`）；图标 `.ic`（24 格、1.5px 线、方头方角，内联 svg）。

**文字** `.display` `.h1` `.h2` `.h3`（宋体）`.h4`（黑体 600）`.title-en`（展名的英文随行）`.kicker`（栏目眉）`.lead` `.body` `.small` `.caption` `.meta` `.num` `.mono` `.link`（墨字陶红下划线，自己站到 24px 高）`.bi`（中文在上、英文在下）。

**版面** `.wrap` `.grid` `.c-1` 到 `.c-12` `.s-2` 到 `.s-10` `.stack` `.stack-tight` `.stack-loose` `.row` `.row-between` `.row-top` `.measure` `.grow`；目录 `.index`（编号、条目、页码三栏，一条一条发丝线）。

**按钮** `.btn`（墨色实心）`.btn-outline`（描边）`.btn-quiet`（下划线）`.btn-accent`（陶红实心，只给预约、购票，一块区域一个）；`.btn-sm` 32 · 默认 40 · `.btn-lg` 48；`.btn-icon` 正方形图标按钮（必须写 `aria-label`）；`.btn-group` 按钮组（`aria-pressed="true"` 的那个墨底）；`.btn-block`。禁用写 `disabled` 或 `aria-disabled="true"`，用浅灰底加石板灰字，不用透明度。
- 用：一块区域只有一个实心按钮；文案动词开头、说清结果。
- 别：胶囊按钮、渐变、阴影；一排三个实心按钮；把陶红实心用在第三级操作上。

**索引标签、分页器、筛选条** `.tabs > .tab`（`.tab-no` 等宽编号，当前项 2px 墨线加陶红编号，`.tab-count` 数量）；`.pager > .page`（40 × 40 方格，当前页墨底，`.pager-gap` 省略号，`.pager-side` 上一页下一页）；`.filters > .chip`（方框描边，`aria-pressed="true"` 变墨底，`.count` 等宽数量）。
- 用：筛选项的数量加起来要等于「全部」；标签最多七个。
- 别：胶囊形导航；分页器超过十个方格还不省略。

**表单** `.field` 包住 `.label`（`.opt` 写「选填」）+ 控件 + `.hint`（`.is-error` / `.is-ok`）；`.form-grid` 两栏表单（`.is-full` 占满）。控件 `.input` `.textarea` `.select` `.select-wrap` `.input-sm` `.input-wrap`（带前置图标）`.affix`（带前后缀）。聚焦是 2px 陶红描边；只读 `[readonly]` 次表面底；出错写 `aria-invalid="true"` 并配一句原因。勾选 `.check`、单选 `.radio`、分段控件 `.segmented > .segment` 都用 `label` 包住 `input`，整行是点击区；勾选是方框、单选是圆点，选中的芯子是陶红。
- 用：标签在上、说明在下；出错原因写成一句人话（「周一闭馆，请换一天」）。
- 别：拿占位字当标签；只用红框表示出错；圆角输入框。

**标签与状态** `.tag`（描边小方框）`.tag-solid` `.tag-accent`；展期状态 `.state` + `.state-on`（展出中，唯一用陶红的状态）`.state-next`（即将开幕，墨线空心方）`.state-install`（布展中，赭黄三角）`.state-closed`（已闭展，石板灰短横）；状态点 `.dot`（方点）+ `.dot-success` 等。
- 用：状态必须有文字，形状是第二重保险，颜色是第三重。
- 别：把标签做成能点的样子；用陶红表示「布展中」或「提醒」。

**展览档期目录表** `.tbl-wrap > .program`。表上压双线（上 2px、下 1px），表头次表面底、下 1px 墨线；行状态：`tr.is-on` 当前展期（陶红浅底 + 左侧 3px 陶红条 + 陶红编号）· `tr.is-next` 即将开幕 · `tr.is-closed` 已闭展（标题退成石板灰）。列：编号 `.p-no`、展览 `.p-title`（宋体展名加英文）、展厅 `.p-hall`、展期 `.p-dates`、天数 `.p-days`（右对齐）、状态、操作 `.p-act`。`tfoot` 合计行上压 2px。
- 年度档期条 `.season`：`.season-axis`（`.season-tick` 刻度，`.season-today-label` 基准日）、`.season-lane`（一条泳道一个展厅）、`.season-track` 里的 `.season-bar`（`style="--x:52.14%;--w:18.75%"`，起点是开幕日，宽度是展期天数；`.is-on` 陶红实心、`.is-next` 虚线框）、`.season-today`（2px 基准日线）、`.season-key` 图例。
- 用：展期含首尾；天数由日期算；同一展厅前后两场留布展期；周六开幕、周日闭展。
- 别：只写月份的展期；起止日和天数对不上；同一天的同一展厅排两场。

**图版画框** `figure.plate` > `.plate-frame`（内衬 24px）+ svg 或 img + `figcaption.plate-cap`（`.fig-no` 等宽编号加陶红刻度、`.plate-title` 宋体标题加衬线斜体英文、`.plate-meta` 媒材与比例、尺寸与来源）。`.plate-bleed` 满幅位图；`.plate-tight` 内衬收到 16px。线描图版 `.dwg`：`.ln`（1px 墨线）`.ln-heavy`（2px）`.ln-muted` `.ln-hair`（虚线）`.ln-accent`、填充 `.fill-soft` `.fill-paper` `.fill-ink` `.fill-accent` `.stone`（引用页面里的斜线图案）、注字 `.t`（12px 等宽，`.t-sans` `.t-ink` `.t-accent` `.t-caps`）。
- 用：图里的线和字都取变量，换主题不用改图；比例尺画在图里；图注写全媒材、比例、尺寸、来源。
- 别：图版加圆角、投影、渐变底；图注排到图的上面；图里的字小于 12px（窄屏时把 `.dwg .t` 放大一档）。

**出版物版权页** `.colophon-card`（上 2px、下 1px）> `.colophon-head`（卷标、宋体书名、英文随行、元信息）+ `.spec`（`.spec-row` 一行一项：`dt` 规格名加英文，`dd` 等宽数值，`small` 是分项；`.spec-group` 分组，组间 2px；`.spec-total` 合计行）+ `.edition`（`.edition-bar` 版别占比条，`style="--n:1000"`；`.edition-key` 图例）。
- 用：页数按「分项 = 合计」拆开写，印数按版别拆开写。
- 别：页数、印数、定价各说各的；把版权页排成表单的样子。

**展厅导览时段表** `.tour`：行是时段（`.tour-slot`），列是星期；格子 `.tour-cell` 是记号 `.tour-mark`（实心方 = 公众、`.tour-mark-hollow` 策展人、`.tour-mark-round` 手语、`.tour-mark-tri` 儿童、`.tour-mark-half` 夜场）加文字；闭馆日整列 `.is-closed` 次表面底，夜场列表头 `.is-night` 陶红。表下 `.tour-sum` 合计、`.tour-key` 图例。开放时间 `.hours`。
- 用：场次落在开放时段里；每种导览用不同形状的记号。
- 别：只靠颜色区分导览类型；排一个停止入场以后才开始的场次。

**导语摘句** `.pull` > `.pull-quote`（宋体 39px，上面 2px 墨线）+ `.pull-en`（衬线斜体原句）+ `.pull-cite`（出处，前面一道陶红刻度）。要强调的半句用 `.pull-quote-accent` 染陶红，一句里只染一次。
- 用：放在展名下面、正文前面，一条只放一句。
- 别：一句里染两处陶红；把摘句做成带引号图标的卡片。

**展厅导视索引** `.halls > .hall`（`.hall-no` 宋体楼层号、`.hall-name` 名称和展期、`.hall-arrow` 方框箭头）；正在展出的那行 `.is-on` 是陶红浅底。**作品标签** `.object-label`（左侧 2px 墨线：`.obj-artist` `.obj-title` `.obj-medium` `.obj-dims` `.obj-credit` `.obj-en`，英文小一号）。**入场价目** `.admission`（`.price` 等宽右对齐，`.is-free` 免票行松绿，`tfoot` 写清票与票之间的关系）。**年表** `.chrono`（`.chrono-year` 等宽年份、`.chrono-body`、`.chrono-where`；当前条目 `.is-on`）。
- 用：作品标签写全艺术家、作品名、年代、媒材、尺寸、来源；价目和年表的数字要对得上。
- 别：在真实馆名、真人作品上套用样张里的虚构条目。

**提示、轻提示、空状态、弹窗、进度** `.notice`（左 3px 墨线）+ `.notice-info` `.notice-success` `.notice-warning`（赭黄浅底）`.notice-danger`（茜红浅底）`.notice-accent`；里面是图标、`.notice-title`、`.notice-text`、可选 `.notice-acts`。轻提示 `.toast`（墨底象牙字，3 秒消失）；空状态 `.empty`（线描图标 + `.empty-title` + `.empty-text` + 一个按钮）；弹窗 `.dialog-stage > .dialog`（标题是一个问题，`.dialog-foot` 按钮写后果，取消类动作放右边用描边）；进度 `.progress`（`style="--p:73.3"`，`.progress-warning` 赭黄线）。
- 用：一句话说清是什么、要做什么；空状态说清为什么空、下一步去哪。
- 别：一屏五六个提示；用轻提示报要处理的错误；空状态只写「暂无数据」。

**导航** 顶栏 `.topbar`（`.brand` 印记加馆名、`.topbar-nav` 当前项 `aria-current` 陶红短线、`.topbar-acts` 搜索和预约）；面包屑 `.crumbs`；页脚 `.imprint`（双线起头、`.imprint-grid` 四栏、`.imprint-bar`）；图录内页页脚 `.folio-foot`。
- 用：导航上最多六个栏目；栏目带等宽编号。
- 别：用粘性顶栏压住内容；导航超过六个栏目。

## 主题

- 日间图录（默认）：写在 `:root`。也可以写 `data-theme="light"`，用来在深色里嵌一块浅色。
- 展厅暗夜画册 `data-theme="dark"`：黑曜石纸 `#141311`、象牙白字 `#F3EFE6`（16.18:1）、暖石板灰次要字 `#B0A99C`（7.96:1）。主按钮反过来用象牙色，黑曜石字对它 16.18:1；陶红调成柔陶红 `#E06D53`，对底 5.73:1；焦点框也用它。
- 给 `html` 或任何一块加 `data-theme`，同一套变量换值，组件不用改；带 `data-theme` 的元素会自己铺上底色和字色。网页要跟随系统时，把 `[data-theme="dark"]` 换成 `@media (prefers-color-scheme: dark) { :root { … } }`。
- 先在日间下调好，再切到暗夜看一遍；两个主题里每个文字配对都要在 4.5:1 以上。并排对比卡里不用粘性定位。

## In English

Folio is a Swiss-grid system for cultural publishing. Ink `#151412` on warm archival paper `#F5F2EB` (16.47:1) with white plates `#FCFBF8` (17.79:1), slate grey `#57534E` for secondary text (6.82:1) and a single terracotta `#A6341B` (6.00:1) reserved for folio numbers, the current exhibition and core actions. A Song serif (Didot for Latin) carries titles and pull quotes, a system sans carries the interface, monospace is reserved for plate numbers, exhibition codes and dimensions. Corners are square, there are no gradients or shadows, a 2px rule opens each section and a 1px hairline separates rows. Add `class="folio"` to `body`, link `tokens.css` then `components.css`, and switch to the dark gallery theme with `data-theme="dark"` (`#141311` with ivory text at 16.18:1 and soft terracotta at 5.73:1). Every schedule, page count, print run and price in the system is expected to add up.
