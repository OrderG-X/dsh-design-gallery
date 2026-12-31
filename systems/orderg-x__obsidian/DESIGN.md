# 黑曜 Obsidian

给工程团队、项目管理和 AI 智能体工作台用的精密暗黑设计系统：四级深冷石墨台阶、1px 发丝冷边、钛白主操作、一点冷钴青。键盘优先，信息密而不挤；附一套「白昼实验室」浅色主题。
A precise dark design system for engineering teams, issue trackers and AI agent workbenches: four graphite layers, hairline cool borders, titanium-white primary actions and a single cobalt accent. Keyboard-first, dense but never cramped, with a matching "Daylight Lab" light theme.

文件：`tokens.css`（设计变量，含两套主题）、`components.css`（组件类，全部取变量）、`components.html`（组件样张，不含脚本）。新页面先 link `tokens.css`，再 link `components.css`，`<body class="canvas">` 铺上画布色、默认字体和等宽数字。

## 适合做什么 / 别拿它做什么

适合工程团队的项目管理、议题追踪、智能体工作台、开发者工具、代码审阅与终端。别用来做面向访客的产品宣传，也别把一次简单确认扩成整套工作台。

## 三种现成的页面排法

- **补丁审阅**。左侧约 240px 给文件树，余下给双行号差异和行内讨论。手机把文件树收成顶端两个文件键，代码换行保留缩进。
- **议题整理**。上方一行是筛选，下面按 2∶1 放议题和详情，标题优先。手机先看标题与状态，展开原行看责任人。
- **任务回放**。中间正文最多 760px，右侧三成放工具调用，错误优先。手机让调用记录紧跟所属步骤，终端置底。

## 容易做俗的地方

别用彩色终端字给普通文案调色。行号、增删符和代码分列对齐；只给改动行铺底。静态报告不画闪烁光标，未绑定的快捷键不要做成键帽。

样张用 `.review-layout` 配对文件选择和补丁。新增行空出旧号，删除行空出新号。表面若叠加选中底色，务必重新测量文字对比度，头像优先使用成对的主色和前景色。

## 原则

1. **层级靠台阶，不靠光**。画布 → 凹陷 → 表面 → 次表面 → 抬升，每级只亮一点点。区分层级用灰阶和 1px 发丝边，不用阴影堆叠、外发光或渐变。
2. **一个钛白，一点钴青**。主操作是钛白底深墨字，一屏只有一个；冷钴青只给链接、焦点、选中标记和「智能体正在运行」。两者加起来一屏不超过三处。拒绝紫色、霓虹和塑料感的发光。
3. **键盘先于鼠标**。每个动作都有快捷键，并且把快捷键写在按钮、菜单和命令面板里；`⌘K` 能到达一切。
4. **密而不挤**。界面基准 13px、列表行 36px、4px 间距基准。靠列对齐和等宽数字建立秩序，不靠框套框。
5. **机器写的字用等宽**。编号、哈希、路径、代码、时间、数字列一律等宽字体；所有数字 `tabular-nums`。
6. **智能体透明可控**。思考过程可以折叠和展开，每次工具调用都标出名字、参数、用时和结果；会改东西的动作默认要人点头。

## 颜色

所有颜色按「角色」命名，换主题只换值。默认主题写在 `:root, [data-theme="dark"]`，浅色主题写在 `[data-theme="light"]`；任何元素都能挂 `data-theme` 做局部换肤。

### 台阶与边

| 角色 | 变量 | 黑曜 | 白昼实验室 | 用在哪 |
| --- | --- | --- | --- | --- |
| 画布 | `--color-bg` | `#0A0B0E` | `#F7F8FA` | 页面最底层、侧边栏 |
| 凹陷 | `--color-sunken` | `#0D0F13` | `#F3F4F7` | 代码、Diff、工具输出 |
| 表面 | `--color-surface` | `#111318` | `#FFFFFF` | 列表、面板、卡片 |
| 次表面 | `--color-surface-2` | `#171A21` | `#F1F3F6` | 输入框、表头、分组头、分段槽 |
| 抬升 | `--color-surface-3` | `#1E222B` | `#E8EBF0` | 悬停、选中导航、键帽 |
| 浮层 | `--color-popover` | `#15181E` | `#FFFFFF` | 命令面板、菜单、轻提示、气泡 |
| 凸起 | `--color-raised` | `#272B35` | `#FFFFFF` | 分段控制里按下的那一格 |
| 发丝边 | `--color-line` | 白 8% | 墨 8% | 行分隔、卡片、面板 |
| 控件边 | `--color-line-2` | 白 12% | 墨 13% | 输入框、次按钮、键帽 |
| 勾选框外圈 | `--color-line-strong` | `#5C6372` | `#8C93A0` | 勾选框、单选框；对表面 3.1:1 |

### 文字

| 角色 | 变量 | 黑曜 | 对比度 | 白昼实验室 | 对比度 |
| --- | --- | --- | --- | --- | --- |
| 正文 | `--color-text` | `#E6E8EC` | 对画布 16.0:1，对表面 15.2:1 | `#0F1115` | 对画布 17.8:1，对表面 18.9:1 |
| 次要 | `--color-muted` | `#9BA1AD` | 对表面 7.2:1，对抬升 6.1:1 | `#555D6B` | 对表面 6.6:1，对次表面 6.0:1 |
| 弱 | `--color-faint` | `#7E8595` | 对表面 5.0:1 | `#646B78` | 对表面 5.4:1 |

弱字只放占位字、行号、禁用态这类非关键信息，正文和可点击的字不用它。

### 主操作、点缀与语义

| 角色 | 变量 | 黑曜 | 白昼实验室 | 对比度（黑曜 / 白昼） |
| --- | --- | --- | --- | --- |
| 主操作 · 钛白 / 石墨 | `--color-primary` | `#F1F5F9` | `#0F1115` | 深墨字 18.0:1 / 冷白字 18.1:1 |
| 点缀 · 冷钴青 | `--color-accent` | `#4EA8DE` | `#0B6FAA` | 对表面 7.1:1 / 5.4:1；软底上 5.7:1 / 4.7:1 |
| 钴青底上的字 | `--color-accent-ink` | `#0A0B0E` | `#FFFFFF` | 7.5:1 / 5.4:1 |
| 成功 · 翠绿 | `--color-success` | `#4CC38A` | `#167A52` | 8.4:1 / 5.3:1 |
| 提醒 · 琥珀 | `--color-warning` | `#E5A443` | `#9A5B06` | 8.6:1 / 5.4:1 |
| 错误 · 绯红 | `--color-danger` | `#F0616D` | `#C0313D` | 5.9:1 / 5.6:1；实心底上的字 6.2:1 / 5.6:1 |
| 信息 · 冷灰 | `--color-info` | `#8B93A1` | `#5B6473` | 6.0:1 / 6.0:1 |
| 焦点 | `--color-focus` | `#4EA8DE` | `#0B6FAA` | 2px 描边，离元素 2px |

每个语义色都配三个变量：`-soft`（12% 左右的软底）、`-line`（软底的边）和本色（字、图标、点）。用法固定为「软底 + 同色字」或「实心底 + 深墨字」，不要「实心底 + 白字」。

### 标签色相

`--hue-red` `--hue-amber` `--hue-green` `--hue-cyan` `--hue-teal` `--hue-steel` `--hue-sand` 七个色相给议题标签、团队标记、头像底和工具徽章用。暗色下在表面上都在 5.8:1 以上（其中六色 ≥ 7:1），浅色下 ≥ 4.8:1。给元素加 `.hue-red` 之类的类，组件内部读 `--hue`。

### 状态、优先级、代码

- 状态：`--status-backlog / -todo / -progress / -review / -done / -canceled`，分别是弱灰、次灰、琥珀、钴青、翠绿、弱灰。
- 优先级：`--prio-urgent` 是绯红实心块，其余三档用 `--prio-on / --prio-off` 两种灰点亮竖条。
- Diff：`--diff-add-bg / -gutter / -word / -sign` 与 `--diff-del-*` 三层深度（行底 10%、行号槽 18%、改动的词 30%）；`--diff-hunk-bg / -ink` 给 `@@` 行。
- 高亮：`--syn-keyword / -string / -fn / -number / -type / -comment / -punct / -prop`，暗色下核心语法色在凹陷色上 ≥ 9:1，标点 ≥ 7.3:1，注释 5.6:1（浅色 5.5:1），降过饱和，不刺眼。
- 终端：`--term-*` 一组，**两套主题里都是黑底**，浅色界面里它就是「窗口里的窗口」。

## 字体

| 变量 | 字体栈 | 用在哪 |
| --- | --- | --- |
| `--font-sans` | system-ui → 各平台系统 UI 字体 → 各平台中文系统黑体 → "Noto Sans SC" → sans-serif | 一切界面文字 |
| `--font-mono` | 系统等宽 → 常见开源等宽 → ui-monospace → "Noto Sans Mono CJK SC" → monospace | 编号、哈希、路径、代码、时间、数字列 |

完整字体栈写在 `tokens.css`。零网络字体，全部是系统自带。`.canvas` 已经设了 `font-variant-numeric: tabular-nums`，所有数字等宽。

### 字号阶梯

| 变量 | 字号 / 行高 | 用在哪 |
| --- | --- | --- |
| `--text-2xs` | 11 / 1.0 | 键帽、徽章、分组小标题（字距 0.06em） |
| `--text-xs` | 12 / 1.5 | 元信息、标签、表头、说明 |
| `--text-sm` | 13 / 1.55 | **默认**：界面正文、列表行、按钮 |
| `--text-md` | 14 / 1.7 | 表单值、对话正文 |
| `--text-lg` | 16 / 1.4 | 面板标题 |
| `--text-xl` | 20 / 1.3 | 页面标题（字距 −0.02em） |
| `--text-2xl` | 24 / 1.25 | 小节标题 |
| `--text-3xl` | 32 / 1.2 | 区块大标题 |
| `--text-4xl` | 44 / 1.05 | 指标大数字（字距 −0.035em） |
| `--text-5xl` | 64 / 1.0 | 封面 |
| `--text-code` | 12.5 / 1.65 | 代码、Diff、终端 |

字重四档：400 正文、500 按钮与导航、600 标题与强调、700 只给极少的数字和标记。20px 以上的标题用负字距 `--tracking-tight`，44px 以上用 `--tracking-tighter`。

## 间距、圆角、尺寸

- **间距**：4px 基准。`--space-1` 4、`-2` 8、`-3` 12、`-4` 16、`-5` 20、`-6` 24、`-8` 32、`-10` 40、`-12` 48、`-16` 64、`-24` 96；`--space-0-5`（2）和 `--space-1-5`（6）只用在控件内部。
- **圆角**：三档加全圆。`--radius-sm` 4（键帽、徽章、勾选框、分段里的格）、`--radius-md` 6（按钮、输入框、列表行、导航项）、`--radius-lg` 8（卡片、面板、命令面板、菜单）、`--radius-full`（头像、标签胶囊、状态圆环）。不出现 12px 以上的圆角。
- **控件高度**：`--control-xs` 20、`-sm` 24、`-md` 28（默认按钮、导航项）、`-lg` 32（表单输入框）、`-xl` 40（命令面板输入行、大按钮）；列表行 `--row-h` 36，紧凑行 `--row-h-compact` 32；侧边栏宽 `--sidebar-w` 232。
- **图标**：16px 线性图标，描边 1.5、圆头圆角，跟随文字颜色；小号 14、12。全部用内联 SVG。

## 阴影与层级

暗色里阴影几乎看不见，所以**浮层 = 发丝边 + 顶部一道内高光 + 深投影**：

| 变量 | 给谁 |
| --- | --- |
| `--shadow-xs` | 主按钮底下 1px |
| `--shadow-sm` | 次按钮、分段按下的格、输出卡 |
| `--shadow-md` | 菜单、气泡、轻提示、终端 |
| `--shadow-lg` | 命令面板、对话框、应用外框 |
| `--highlight-top` | 浮层顶部 1px 内高光 |
| `--ring-focus` | 需要用阴影画焦点环时 |

叠放层级：`--z-sticky` 10 → `--z-dropdown` 20 → `--z-overlay` 40 → `--z-palette` 50 → `--z-toast` 60 → `--z-tooltip` 70。

## 动效

短、准、不回弹。`--dur-1` 90ms（悬停、按下）、`--dur-2` 160ms（展开、切换）、`--dur-3` 240ms（浮层进出）；缓动用 `--ease-out`。只有三处会一直动：转圈 `.spinner`、运行中步骤、流光文字 `.shimmer`；用户系统开了「减少动态效果」时全部静止。

## 组件

下面每一节都写了类名、用法和宜 / 忌。完整写法见 `components.html`。

### 按钮 `.btn`

- 变体：`.btn-primary`（钛白）、`.btn-secondary`（次表面 + 控件边，默认）、`.btn-ghost`（透明）、`.btn-accent`（钴青软底，只给「交给智能体」这类特殊动作）、`.btn-danger`（绯红软底）、`.btn-danger-solid`（绯红实心 + 深墨字）。
- 尺寸：`.is-sm` 24、默认 28、`.is-lg` 32、`.is-xl` 40；`.is-icon` 方形；`.is-block` 撑满。
- 状态：`.is-loading`（字变透明、中间转圈）、`[disabled]` 或 `.is-disabled`（45% 不透明）。
- 按钮里可以放 `<kbd class="kbd">`，键帽自动跟随按钮颜色。`.btn-group` 拼成分段按钮或「主操作 + 下拉」。
- 图标按钮 `.icon-btn`：透明底、次要色图标，悬停变抬升色；`aria-pressed="true"` 表示开着。

**宜**：一屏只放一个钛白主按钮；把快捷键写在按钮里。**忌**：彩色渐变、外发光、大圆角、两个主按钮并排。

### 键帽 `.kbd`

18px 高、4px 圆角、抬升色底、控件边，底部多一道 1px 内阴影当「键程」。`.is-sm` 16、`.is-lg` 24、`.is-pressed` 钛白实心表示按下。组合键用 `.kbd-combo` 包起来（间距 2px）；先后按的键中间放 `<span class="kbd-then">然后</span>`。速查表用 `.shortcut-list`（`dl`，左动作右键帽）。

**宜**：用符号 ⌘ ⇧ ⌥ ⌃ ↵ ⌫，比写 Command 更短。**忌**：键帽里放整句话；键帽颜色比按钮还抢眼。

### 徽章、标签胶囊、计数

- `.badge`：18px、4px 圆角，用来标状态和类型；`.is-accent / -success / -warning / -danger / -info / -outline / -mono`，可内嵌 `.dot` 或 `.spinner`。
- `.tag`：议题标签胶囊，20px 全圆、控件边、前面一个 6px 色点，色点读 `--hue`；`.is-filled` 色相软底、`.is-plain` 不带点。
- `.counter`：16px 全圆数字，`.is-accent` 给未读。
- `.chip`：20px 小方块，时间轴和输出卡里引用状态、哈希、分支时用；`.is-mono` 等宽。

**宜**：一个议题最多两个标签，多了收进「+2」。**忌**：用标签底色区分优先级——优先级有自己的图标。

### 头像 `.avatar` 与智能体标记 `.agent-mark`

人的头像是 20px 圆，色相软底 + 同色首字；`.is-xs / -md / -lg / -xl` 换尺寸，`.is-online` 加在线点，`.is-empty` 表示未指派。`.avatar-stack` 叠放并用表面色描 2px 边。智能体统一用 `.agent-mark`：钛白底的六棱晶面图标、6px 圆角；`.is-running` 外加一圈钴青。

**宜**：人和智能体一眼区分——圆是人，方是智能体。**忌**：给智能体用拟人头像或彩色渐变。

### 状态圆环 `.status` 与优先级 `.prio`

- `.status` 14px 圆环，按 `--p`（0–100）画内部扇形：`.is-backlog` 虚线、`.is-todo` 空环、`.is-progress` 50%、`.is-review` 75%、`.is-done` 实心对勾、`.is-canceled` 实心叉。进度不是 50 时直接写 `style="--p:25"`。
- `.prio` 14px：三根竖条，`.is-low / -med / -high` 点亮一到三根；`.is-urgent` 绯红实心块加「!」；`.is-none` 三个短横。

**宜**：状态圆环和文字永远同时出现在第一次见面的地方（分组头、筛选条）。**忌**：只用颜色区分状态——圆环的填充比例本身就是信息。

### 高密度议题列表 `.issue-list`

```html
<div class="issue-list">
  <div class="issue-group"><span class="status is-progress"></span>进行中<span class="count">4</span></div>
  <a class="issue-row" href="#">
    <span class="prio is-high"><i></i><i></i><i></i></span>
    <span class="issue-id">OBS-479</span>
    <span class="status is-progress"></span>
    <span class="issue-title">命令面板支持模糊拼音匹配</span>
    <span class="issue-meta"><span class="tag hue-cyan">体验</span></span>
    <span class="issue-est">3</span>
    <span class="avatar hue-amber">周</span>
    <span class="issue-date">12-06</span>
  </a>
</div>
```

- 行高 36（`.is-compact` 32），行间只有 1px 发丝边；悬停变次表面。
- `.is-selected`：钴青软底 + 左侧 2px 钴青竖线（多选）；`.is-focused`：一圈钴青细边（键盘光标）；`.is-done`：标题降为次要色。
- 列顺序固定：优先级 → 编号（等宽 62px）→ 状态 → 标题（占满剩余）→ 子议题 `.issue-sub` → 标签 → 估点 `.issue-est` → 负责人 → 日期（等宽 44px，右对齐）。
- 外框 `.is-flush` 去掉圆角和边，用在应用主区里。

**宜**：`J` / `K` 上下、`X` 选中、`S` 改状态、`I` 指派给我。**忌**：斑马纹、卡片化、每行加阴影；标题折行（超长用省略号，详情页再看全文）。

### 命令面板 `.cmdk`

结构：`.cmdk-head`（作用域 `.cmdk-scope` + 搜索图标 + `.cmdk-field` + `esc` 键帽）→ `.cmdk-list`（`.cmdk-label` 分组名 + `.cmdk-item` 条目）→ `.cmdk-foot`（键盘说明）。

- 宽 640（`max-width`），浮层色 + `--shadow-lg`，下面垫 `--color-overlay`（72% 黑）。
- 条目 36px：图标、`.cmdk-text`、弱字说明 `.cmdk-desc`、右侧键帽或徽章。`aria-selected="true"` 是选中行：抬升色 + 左侧 2px 钴青竖线。
- 命中的字用 `<mark>`：钴青加粗、不加底色。
- 分组顺序：建议 → 议题 → 智能体 → 跳转。没有结果时用 `.cmdk-empty` 说清可以搜什么。

**宜**：每个能点的动作都能在这里搜到，并标出它自己的快捷键。**忌**：放图片、卡片、推荐位；超过 8 条不分组。

### AI 工作台

| 部件 | 类名 | 说明 |
| --- | --- | --- |
| 会话 | `.thread` `.msg` `.msg-user` `.msg-meta` `.msg-text` | 24px 头像栏 + 正文栏；人的消息放次表面气泡，智能体的直接排在表面上 |
| 引用 | `.msg-refs` `.ref-chip` | 被引用的议题、文件，等宽小块；`.is-sans` 用黑体 |
| 思考过程 | `details.reasoning` + `summary` | 默认折叠成「思考了 14 秒 · 5 步」，点开是 `.steps` |
| 步骤 | `.step.is-done / -running / -pending / -error` | 16px 标记 + 标题 + 说明 + 右侧等宽用时，竖线把步骤串起来 |
| 工具调用 | `.tool-call` `.tool-head` `.tool-badge` `.tool-args` `.tool-time` `.tool-out` | 凹陷色小卡；结果用等宽字，`.hl` 高亮、`.ok` / `.bad` 标结果 |
| 结构化输出 | `.output-card` `.output-head` `.output-grid` `.output-foot` | 键值表 + 底部操作条；右下角写 tokens 和用时 |
| 输入框 | `.composer` `.composer-ctx` `.composer-input` `.composer-bar` | 上下文胶囊 + 多行输入 + 模式分段 + 发送；`⌘↵` 发送 |
| 进行中 | `.spinner` `.shimmer` | 钴青转圈、流光文字 |

工具徽章按风险上色：`.is-search` 青绿（只读搜索）、`.is-read` 钢蓝（只读打开）、`.is-write` 琥珀（会改代码，默认要确认）、`.is-exec` 钴青（会执行）、`.is-fail` 绯红（失败，自动展开输出）。

**宜**：写清每一步用了多久、调了什么、结果是什么；会改东西的动作给「采纳」按钮而不是自动生效。**忌**：紫色渐变气泡、星光粒子、打字机光标；把思考过程默认全部展开刷屏。

### 代码 Diff `.diff`

- `.diff-head`：文件图标、`.diff-path`（目录弱、文件名强）、`.diff-stat`（+ / − 等宽）、`.diff-blocks`（五格增删比例）、视图切换和「已看过」。
- `.diff-body` 里每行是 `.dl`：旧行号、新行号、符号、`<code>`；`.is-add` / `.is-del` / `.is-hunk` / `.is-fold`。改动的词包 `.w-add` / `.w-del`。
- 行内评审：在行之间插入 `.diff-comment`，左边对齐到代码列。
- 代码高亮记号：`.tk-k` 关键字、`.tk-s` 字符串、`.tk-f` 函数、`.tk-n` 数字、`.tk-t` 类型、`.tk-c` 注释、`.tk-p` 标点、`.tk-v` 属性。普通代码块用 `.code-block`。

**宜**：行号、符号列不可选中，复制代码时干净。**忌**：用饱和的大红大绿铺满整行。

### 终端 `.terminal`

`.term-head`（三个中性圆点、`.term-tab` 标签、操作按钮）+ `pre.term-body`。颜色类：`.t-prompt` 提示符、`.t-branch` 分支、`.t-ok` `.t-warn` `.t-err` `.t-dim` `.t-b`、`.t-tag.is-ok / .is-err` 反色小标签、`.t-cursor` 闪烁光标。终端在两套主题里都是黑底。

### 导航

- 侧边栏 `.sidebar`：画布色，比主区暗一级。`.sidebar-head` 工作区切换、`.nav-search` 搜索入口（带 `⌘K`）、`.nav-item`（28px，`aria-current="page"` 为当前）、`.nav-item.is-child` 子项、`.nav-section` 分组名、`.nav-count` 计数、`.team-mark` 团队色块、`.sidebar-foot` 用户。
- 顶栏 `.view-head`（44px）+ 面包屑 `.crumbs`。
- 页签 `.tabs`：当前项钛白 2px 下划线；`.tabs.is-pill` 胶囊页签。
- 分段控制 `.segmented` + `.seg[aria-pressed]`：按下的格是凸起色 + 小阴影；`.is-sm` `.is-icon` `.is-block`。
- 筛选条 `.filter-bar` + `.filter-chip`（键 / 运算 / 值 / 移除 四段）。
- 菜单 `.menu`、`.menu-label`、`.menu-item`（`.is-active` `.is-danger`，右侧键帽）、`.menu-sep`；气泡 `.tooltip`、`.tooltip.is-inverse`。

**宜**：当前项用抬升色而不是彩色。**忌**：侧边栏超过两层嵌套；导航项里塞徽章、标签、头像三样以上。

### 表单

- `.field` 竖排：`.label`（12px 中粗，`.opt` 写「选填」）→ 控件 → `.hint`（`.is-error` 绯红、`.is-success` 翠绿，可带图标）。
- `.input` `.select`（外包 `.select-wrap` 放箭头图标）`.textarea`：32px、6px 圆角、次表面填充 + 控件边。聚焦边变钴青并加 3px 钴青软光圈；`aria-invalid="true"` 换成绯红。`.is-mono` 等宽。
- `.input-group`：前后缀 `.affix`、图标、键帽、图标按钮都能放进同一个框，比如带「显示 / 复制 / 轮换」的令牌框。
- `.check` `.radio`：16px，选中是钛白（浅色主题为石墨）实心；`.is-mixed` 半选；`.is-top` 配说明文字 `.sub`。
- `.switch`：28×16，打开是钛白轨道 + 深墨圆钮。
- `.slider`：4px 轨道，已选部分用 `--v` 控制（如 `style="--v:20%"`）；右侧 `output` 等宽显示数值。
- `.setting-row`：设置页一行，左边标题和说明，右边控件。

**宜**：错误提示写「怎么改」，例如「只能用小写字母、数字、- 和 /」。**忌**：只把框变红不说原因；占位字代替标签。

### 提示条、轻提示、空状态

- `.notice`：内容里的提示条，软底 + 同色边 + 同色图标；`.is-accent / -success / -warning / -danger`，`.is-bar` 单行，`.is-quiet` 表面色。
- `.toast`：浮层色 + `--shadow-md`，最宽 440；左图标、文字、`.toast-action`（撤销 / 重试，可带键帽）、关闭。放在右下角，5 秒消失，悬停暂停。
- `.empty`：44px 圆形图标、一句标题、一句为什么、一到两个去处；不写「暂无数据」。

### 时间轴 `.timeline`

`.tl-item` = 20px 节点 `.tl-node`（`.is-accent / -success / -warning / -danger`，或 `.is-avatar` 放头像 / 智能体标记）+ `.tl-text`（人名加粗、`.chip` 引用状态和哈希、`.tl-time` 等宽时间）+ 可选 `.tl-card` 评论或摘要。节点之间一根 1px 竖线。人、智能体、系统事件放在同一条线上。

### 指标与表格

- `.stat`：`.stat-label` → `.stat-value`（26px 半粗、负字距、等宽）+ `.delta.is-up / -down / -flat` → 迷你图 `.spark`（一条 `.line` + 一块 `.area`）或柱条 `.bars`。
- `.progress`（4px）与 `.progress.is-stacked`（多段）；`.ring` 圆环进度（`--v`）。
- `.table-wrap > .table`：表头次表面 32px、行 38px、数字列 `.num` 右对齐等宽；排序列用 `.sort` 加箭头。

### 应用外框

`.app`（侧栏 + 主区）和 `.app.has-panel`（再加 360px 右侧面板）；`.app-main`、`.app-panel`、`.panel-head / -body / -foot`、`.window-bar`。样张首屏就是这套外框：侧边栏 + 议题列表 + 智能体面板。

## 主题

- 默认黑曜：`<html data-theme="dark">`，也可以不写。
- 白昼实验室：`<html data-theme="light">`。
- 局部换主题：`<section class="canvas" data-theme="light">…</section>`。

白昼实验室不是简单反色：台阶方向反过来（越抬升越浅灰）、主操作从钛白换成石墨、钴青加深到 `#0B6FAA` 保证 4.5:1、语义色全部加深到 ≥ 5.3:1、阴影换成冷墨色。终端、代码高亮的终端部分保持黑底。

## 可访问性

- 正文、次要字、所有语义字在两套主题里都 ≥ 4.5:1；勾选框外圈等非文字元素 ≥ 3:1。
- 焦点一律可见：`:focus-visible` 2px 钴青描边、离元素 2px；输入框用边色 + 3px 软光圈。
- 状态不只靠颜色：圆环填充比例、优先级竖条数量、图标形状都带信息。
- 动效全部尊重 `prefers-reduced-motion`。
- 键盘优先：所有动作都有快捷键，并在界面上标出来。

## 起步

```html
<!doctype html>
<html lang="zh" data-theme="dark">
<head>
  <meta charset="utf-8">
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="components.css">
</head>
<body class="canvas">
  <div class="app">
    <nav class="sidebar">…</nav>
    <main class="app-main">
      <div class="view-head">…</div>
      <div class="issue-list is-flush">…</div>
    </main>
  </div>
</body>
</html>
```

示例数据均为虚构，演示邮箱统一用 ops@example.com。
