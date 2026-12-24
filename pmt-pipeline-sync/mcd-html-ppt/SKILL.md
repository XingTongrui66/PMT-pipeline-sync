---
name: mcd-html-ppt
description: McD HTML PPT — 麦当劳品牌风格单文件网页演示文稿生成器。 只需描述主题，即可生成完整的单文件 HTML 横向翻页 PPT，浏览器直接打开，无需安装软件。 核心能力：19 种版式 + 品牌设计规范，Chart.js 图表 + 纯 HTML 甘特图， 键盘/触控/滚轮翻页、ESC 索引、激光笔，三种入口（从零生成/大纲文档转换/PPTX转HTML）。 适用场景：麦当劳内部项目汇报、产品介绍、数据展示、团队分享。
version: 1.0.1
keywords: [mcd ppt, html]
---

## 这个 Skill 做什么

生成一份**单文件 HTML**的横向翻页 PPT，视觉基调是麦当劳品牌规范：

- **麦当劳金 #FFBC0D + 麦当劳红 #DB0007 + 白底**
- **芝士条顶部装饰** + 品牌 Bullet 图标（芝麻/箭头/薯条）
- **19 种版式**：封面、目录、章节封面、Pillar、矩阵、左文右图、对比表格、设备展示、时间线、图表、Bento Grid、甘特图、路线图等
- **Chart.js 图表**（6 种）+ **纯 HTML 甘特图**（文字始终可见，不依赖第三方库）
- **横向翻页**（键盘 ← →、滚轮、触屏、底部圆点、ESC 索引）

## 何时使用

**合适**：麦当劳内部分享、项目汇报、产品介绍、数据展示、设计规范手册
**不合适**：非麦当劳品牌的 PPT、需要多人协作编辑的场景

## 3 种入口

### A：从零开始
用户说"帮我做一个关于 XX 的 PPT" → 走完整 6 步工作流

### B：有大纲/文档
用户说"根据这个文档做 PPT" + 拖入文档 → 跳过澄清，直接匹配版式生成

### C：有 PPTX 转换
用户说"把这个 PPT 转成 HTML" + 拖入 .pptx → 运行 `scripts/extract_pptx.py` 提取 → 映射版式 → 生成

## 工作流

### Step 1 · 需求澄清（🚨 强制门禁 — 不问完不许动手）

**这是整个工作流的第一道关卡。无论用户多着急，都必须先完成需求澄清，再进入 Step 2。**

#### 跳过条件（仅以下情况可以跳过）

- 用户已提供**完整大纲**（含每页标题 + 内容要点）**且**附带了图片素材
- 用户明确说"不用问了，直接做"

**除此之外，一律先问再做。** 用户只给了一句话主题（如"帮我做个手机点餐的 PPT"）绝对不算完整大纲，必须澄清。

#### 必问的 5 个问题

收到用户的 PPT 需求后，**立即**用以下格式回复，不要夹带任何代码或文件操作：

> 好的，开始之前我需要确认几个问题：
>
> 1. **受众是谁？在什么场景分享？**（例：给老板汇报 / 团队内部分享 / 对外客户演示）
> 2. **大概想要多少页？**（参考：10 页 ≈ 15 分钟演讲）
> 3. **有没有现成的素材/图片/截图要用？**（有的话请放到项目的 `images/` 目录下，或者拖进对话。放到 `images/` 目录的图片会用相对路径引用，分享时不会丢失）
> 4. **有没有必须包含的内容？**（例：特定数据、功能模块、时间节点、团队介绍）
> 5. **有没有不能出现的内容？**（例：未公开的数据、竞品信息）

#### 首次使用额外问题

如果是用户**第一次**使用此 Skill（之前对话中没有生成过 PPT），还需要额外问：

> 6. **封面上的部门名称填什么？**（例：IT · Digital、Marketing、Operations）
> 7. **封面上的作者/署名填什么？**（例：你的名字、团队名）

用户回答后记住这两个值，后续同一用户再次使用时直接复用，不再重复询问。

| # | 问题 | 为什么问 | 不问的后果 |
|---|---|---|---|
| 1 | 受众是谁？分享场景？ | 决定语言风格和内容深度 | 语气不对，要重做 |
| 2 | 大概多少页？ | 10 页 ≈ 15 分钟 | 做多了浪费，做少了不够 |
| 3 | 有没有素材/图片？ | 有就引导放 `images/`，没有用品牌图库 | 图片路径不对，分享时丢失 |
| 4 | 有没有必须包含的内容？ | 避免遗漏关键信息 | 缺内容，要补页 |
| 5 | 有没有不能出现的内容？ | 避免敏感信息泄露 | 出了问题要返工 |

#### 用户回答后

- 如果 5 个问题都有了答案（用户可以一次性回答，也可以说"没特别要求"），进入 Step 2
- 如果用户只回答了部分，对未回答的问题使用合理默认值，并告知用户你的假设
- **在进入 Step 2 之前，先用一段话总结你理解的需求，让用户确认**

### Step 1.5 · 输出 Design Spec（🚨 强制 — 用户确认后才能进入 Step 2）

用户回答完 Step 1 的问题后，主 agent **必须先完成以下 7 步，再进入 Step 2**：

1. 根据用户回答，规划完整大纲（每页：页码、类型、版式、标题、内容摘要）
2. 预分配卡片样式（相邻正文页不重复，从 A/B/C/D/E/F 池中轮换）
3. 预分配所有 Chart.js canvas id（全局唯一，格式 `chart-pN`）
4. 确定目录跳转映射（`go(N)` 页码，与大纲页码严格对应）
5. 列出素材清单（已有 / 待用户提供）
6. 用 `fsWrite` 写入 `项目/design-spec.md`
7. 在聊天里展示**精简版大纲**（只含页码、类型、标题、内容摘要），问用户："这个结构你看一下，有没有要调整的？"

**用户确认（或说"没问题"/"OK"）后，才能进入 Step 2。**
如果用户要求修改，更新 `design-spec.md`，再次展示，再次确认。

#### 展示给用户的精简大纲格式

只展示用户关心的内容，**不展示版式名、卡片样式、轮换策略**（这些是 AI 内部决策，写在 `design-spec.md` 里即可）：

```markdown
| 页码 | 类型 | 标题 | 内容摘要 |
|------|------|------|----------|
| 1 | 封面 | {标题} | 副标题：{副标题} |
| 2 | 目录 | 目录 | {Part列表} |
| 3 | 章节封面 | Part 1 {名称} | — |
| 4 | 正文 | {标题} | {具体内容要点} |
| … | … | … | … |
| N | 致谢 | 谢谢 | — |
```

#### 完整 Design Spec 文档格式（写入文件，不展示给用户）

```markdown
# Design Spec · {PPT 标题}
生成时间：{YYYY-MM-DD}
项目路径：{项目目录名}/

## 基本信息
- 受众：{受众描述}
- 场景：{分享场景}
- 总页数：{N} 页
- 封面图：covers/cover1.png
- 部门：{部门名称}
- 作者：{作者署名}

## 结构大纲

| 页码 | 类型 | 版式 | 标题 | 内容摘要 | 卡片样式 |
|------|------|------|------|----------|----------|
| 1 | 封面 | cover | {标题} | 副标题：{副标题} | — |
| 2 | 目录 | toc | 目录 | {Part列表} | — |
| 3 | 章节封面 | chapter | Part 1 {名称} | — | — |
| 4 | 正文 | {版式} | {标题} | {内容摘要} | A |
| … | … | … | … | … | … |
| N | 致谢 | thankyou | 谢谢 | endings/thankyou.svg | — |

## 图表规划

| 页码 | 图表类型 | Canvas ID | 数据摘要 |
|------|----------|-----------|----------|
| {N} | {类型} | chart-p{N} | {数据描述} |

## 卡片样式分配

相邻正文页卡片样式不重复，分配如下：
- 第 {N} 页：{样式名}（{样式描述}）
- …

## 素材清单

| 用途 | 文件路径 | 状态 |
|------|----------|------|
| 封面背景 | covers/cover1.png | ✅ 已有 |
| {用途} | images/{文件名} | ⚠️ 待用户提供 |

## 目录跳转映射

| 目录项 | 跳转页码 |
|--------|----------|
| {Part 名称} | go({N}) |
| … | … |
```

#### 为什么这一步不能省

| 省掉的后果 | 说明 |
|------------|------|
| 卡片样式重复 | 相邻页都用了 A 样式，视觉疲劳 |
| 目录跳转错误 | `go(N)` 页码和实际 section 顺序对不上 |
| sub-agent 风格漂移 | 各包 AI 自由发挥，整体不一致 |
| 用户修改无锚点 | "改第 5 页"时 AI 不知道第 5 页原来是什么 |

#### spec 在后续步骤中的用途

- **Step 4**：主 agent 按 spec 大纲表格逐页分配版式，不自由发挥
- **分包并行**：主 agent 把 spec 里对应行的内容内联到 sub-agent prompt，sub-agent 不需要读 spec 文件
- **用户修改**：先改 spec，再重新生成对应页，保持文档和代码同步

---

### Step 2 · 拷贝模板

```bash
mkdir -p "项目/images"
cp "<SKILL_ROOT>/assets/template.html" "项目/index.html"
cp -r "<SKILL_ROOT>/assets/brand-library/"* "项目/"
```

拷贝后立刻改 `<title>` 占位符。

> **图片说明**：品牌图库的位图以 SVG 嵌入格式分发（base64 数据嵌入 SVG 标签内），无需额外解码步骤，拷贝即用。

**引导用户放图**：如果用户有自己的截图、照片、图表等素材，提醒他们放到 `images/` 目录下。AI 引用时统一用 `images/xxx.png` 相对路径，确保分享整个文件夹时图片不丢失。不要用绝对路径或项目外的路径。

### Step 3 · 类名预检（**最重要**）

**在写任何 slide 之前**，必须 Read `assets/template.html` 的 `<style>` 块，确认 layouts.md 用到的类都存在。

常见类名清单见 `references/layouts.md` 顶部的 Pre-flight 列表。

**template.html 是唯一的类名来源——不要发明新类名。**

### Step 4 · 挑版式填内容

1. 打开 `references/layouts.md`，按 PPT 结构挑版式
2. 粘贴骨架代码到 `<!-- SLIDES_HERE -->` 位置
3. 改文案、图片路径、页码

**PPT 结构模板**：
```
封面 → 目录 → Part 1 章节封面 → 正文页...
→ Part 2 章节封面 → 正文页...
→ 子章节封面 → 正文页...
→ 总结 → Q&A → 致谢
```

#### 🚀 分包并行策略（≥ 12 页时强制启用）

当 PPT 总页数 **≥ 12 页**时，必须使用 sub-agent 并行生成，禁止主 agent 串行逐页写入（会因上下文膨胀导致超时卡死）。

**≤ 11 页**时可以由主 agent 直接生成（分 2-3 个 `fsWrite` 写入工作区临时文件再 `cat` 拼接）。

##### 并行生成流程

```
主 Agent（协调者）
│
├── 1. 确定完整大纲（每页：页码、版式、标题、内容摘要）
├── 2. 拆模板：head -n / tail -n 得到 top + bottom
├── 3. 按章节分包，每包 4-5 页，生成分包清单：
│      （23 页示例：分 5 包，每包 4-5 页）
│      Pack A: 封面 + 目录 + Part1 封面 + 正文（页 1-5）
│      Pack B: Part2 封面 + 正文（页 6-10）
│      Pack C: 正文（页 11-14）
│      Pack D: Part4 封面 + 正文（页 15-19）
│      Pack E: 正文 + Q&A + 致谢（页 20-23）
│
├── 4. 并行调用 sub-agent（invokeSubAgent: general-task-execution）
│      每个 sub-agent 收到：
│      · 自己负责的页码范围和每页的版式+内容
│      · **直接在 prompt 中内联该包用到的版式骨架代码**（不让 sub-agent 读 layouts.md）
│      · 卡片样式分配表（主 agent 预分配，避免相邻页重复）
│      · 输出要求：写入 `项目/slides_packX.html`，纯 <section> 标签
│      ⚡ **关键优化**：不要让 sub-agent 读 layouts.md / components.md，
│         主 agent 在 prompt 中只内联该包需要的版式骨架（通常 2-3 种），
│         省掉 sub-agent 读文件的时间
│
├── 5. 等所有 sub-agent 完成后，主 agent 拼接：
│      cat top + slides_packA-E + bottom > index.html
│
└── 6. 验证 + 注入甘特图 JS（如有）+ 清理临时文件
```

##### 速度优化要点

| 优化项 | 做法 | 效果 |
|---|---|---|
| 包大小 | 每包 **4-5 页**，不超过 5 页 | 单包生成时间缩短 40% |
| 并行数 | 20+ 页用 **5-6 个** sub-agent | 总时间 ≈ 单包时间 |
| 省读文件 | 版式骨架**内联到 prompt**，不让 sub-agent 读 layouts.md | 每包省 3-5 秒 |
| prompt 精简 | 只给该包用到的版式骨架，不给全部 19 种 | 减少 sub-agent 上下文，加速生成 |
| contextFiles | 不传 contextFiles，所有信息都在 prompt 里 | 避免 sub-agent 额外读文件 |

##### Sub-Agent Prompt 模板

给每个 sub-agent 的 prompt 必须包含以下信息（**所有信息都在 prompt 里，不传 contextFiles**）：

```
你是 McD HTML PPT 的 slide 生成器。请严格按以下要求生成 HTML slides：

【任务】生成第 {startPage}-{endPage} 页的 HTML，每页一个 <section>。
【输出】用 fsWrite 写入文件 `{项目路径}/slides_pack{X}.html`，只包含 <section>...</section> 标签，不要 <html>/<head>/<body>。

【版式骨架（直接使用，不要读文件）】
{这里只粘贴该包用到的 2-3 种版式骨架代码，从 layouts.md 中摘取}

【类名约束】只使用以下 CSS 类名，不发明新类名：
slide, light, dark, cover, hero, no-cheese, frame, chrome,
h-hero, h-xl, h-lg, h-md, h-sm, lead, body, meta, meta-row,
tbox, tbox-gray, tbox-gold-border, tbox-gold-bg, tbox-red,
stat-card, stat-nb, stat-label, stat-note, stat-unit,
num-circle, num-gold, num-black, num-red,
line-gold, line-black, line-red
自定义样式用 inline style。

【图标】用 Lucide 图标（<i data-lucide="xxx">），不用 emoji。
【图片路径】品牌图库用相对路径（bg/、covers/、decor/、logos/、endings/），用户素材用 images/。

【每页详细要求】
第 {N} 页：版式={版式名}，标题={标题}，内容={内容摘要}，卡片样式={预分配样式}
...（逐页列出）

【硬规则】
- 不修改 :root 主题色
- 不在金色背景上用白色文字
- 最后一页如果是致谢页，用 endings/thankyou.svg
- bullet 只用 bullet-sesame 和 bullet-arrow
- 相邻卡片页样式不重复（已在上面预分配）
```

##### 分包注意事项

| 事项 | 说明 |
|---|---|
| 每包上限 | **不超过 5 页**，20+ 页至少分 5 包 |
| 不传 contextFiles | 所有信息内联到 prompt，sub-agent 不需要读任何文件 |
| 只给需要的骨架 | 从 layouts.md 摘取该包用到的版式（通常 2-3 种），不给全部 19 种 |
| 页码连续性 | 主 agent 在大纲中标好绝对页码，sub-agent 的 `go(N)` 跳转用绝对页码 |
| 目录跳转 | 目录页的 `go(N)` 必须由主 agent 在大纲阶段确定，写入 Pack A |
| 卡片样式轮换 | 主 agent 预分配每页的卡片样式（A/B/C/D/E/F），写入分包清单，sub-agent 不自行决定 |
| 甘特图 JS | 甘特图渲染脚本只能有一份，由主 agent 在拼接后统一注入到 `</body>` 前 |
| Chart.js 图表 | 每个 sub-agent 生成的 `<canvas id>` 必须全局唯一，主 agent 在大纲中预分配 id |
| section 标签 | 每个 sub-agent 输出的文件必须 `<section>` 和 `</section>` 数量一致 |

### Step 5 · 自检

打开 `references/checklist.md`，逐项对照。P0 级别必须全部通过。

**特别注意**：
- 浏览器标题显示的 slide 总数是否正确
- 内容没有和 `#hint` 重叠
- 设备展示页没有被裁切

### Step 6 · 预览迭代

```bash
open "项目/index.html"
```

根据用户反馈修改——90% 的调整都是改 inline style。

## 图片约定

### 目录结构

```
项目/
├── index.html
├── bg/              ← 背景图
├── covers/          ← 封面图
├── decor/           ← 装饰（芝士条、bullets）
├── logos/           ← Logo
├── endings/         ← Q&A / 致谢
├── ui-placeholder/  ← UI 截图
└── images/          ← 内容图片
```

### 换图方式

**方式 1：同名覆盖**（推荐）
把新图片命名为和旧图片相同的文件名，直接覆盖。HTML 不用改。

**方式 2：告诉 AI**
"第 N 页的图片换成 /路径/新图片.png"

### 规格建议

- 背景图 ≥ 1920px 宽
- PC 截图 1440×900
- 移动端截图 375×812
- JPG 用于照片，PNG 用于 UI 截图，SVG 用于矢量

## 常用对话指令

| 用户说 | AI 做什么 |
|---|---|
| "用 cover2 的封面" | 封面页 `data-bg` 改为 `covers/cover2.svg` |
| "用 cover3 的封面" | 封面页 `data-bg` 改为 `covers/cover3.svg` |
| "换个封面样式" | 展示 3 种封面预览，让用户选择 |
| "用 3 列 Pillar 版式" | 从 layouts.md 粘骨架 |
| "加一页甘特图" | 插入纯 HTML 甘特图版式 |
| "第 N 页图片换成 /路径/xxx.png" | 更新 src 路径 |
| "加一个 Part 3 章节" | 插入章节封面 + 更新目录跳转 |
| "用 bullet-sesame 样式" | 用芝麻图标的 bullet 列表 |
| "用 card-goldHeader 卡片" | 用金底标题头卡片 |
| "配色用纸袋褐" | 从色板取 #C2935C |

## 资源文件导览

```
mcd-html-ppt/
├── SKILL.md              ← 你正在读
├── assets/
│   ├── template.html     ← 种子模板（CSS+JS，slide 区域空）
│   └── brand-library/    ← 品牌图库
├── references/
│   ├── layouts.md        ← 19 种版式骨架（可直接粘贴）
│   ├── components.md     ← 组件手册（卡片/bullet/图表/甘特图）
│   ├── design-spec.md    ← 设计规范（字体/配色/间距）
│   ├── brand-library.md  ← 图片索引表
│   └── checklist.md      ← 质量检查清单（P0/P1/P2/P3）
└── scripts/
    └── extract_pptx.py   ← PPTX 提取脚本
```

**加载顺序建议**：
1. 先读完 `SKILL.md`（这个文件）了解整体
2. **动手前 Read `assets/template.html` 的 `<style>` 块**——类名的唯一来源
3. 读 `layouts.md` 挑版式（顶部有 Pre-flight 类名清单）
4. 细节调整时读 `components.md` 查组件
5. 生成后读 `checklist.md` 自检

## 核心设计原则

1. **白底为主** — 正文页用白底，不用黑底。背景图只在章节封面/总结页使用
2. **内容不能溢出** — 不能和 `#hint`/`#page-num` 重叠，`overflow:hidden` 兜底
3. **template.html 是唯一类名来源** — 不发明新类名，自定义用 inline style
4. **图片用 height:Nvh** — 不用 `aspect-ratio`（网格内会撑破）
5. **并列卡片等高居中** — `align-items:stretch` + `align-content:center`
6. **用 Lucide 图标** — 不用 emoji
7. **色彩比例 70/20/10** — 70% 白 + 20% 金 + 10% 红

## 硬规则

- ❌ 不修改 `:root` 里的主题色变量
- ❌ 不在金色背景上用白色文字
- ❌ 不用 emoji 作图标
- ❌ 不用 `aspect-ratio` 在网格内
- ❌ 不发明新 CSS 类名
- ❌ 甘特图容器内不能让事件冒泡到翻页
- ❌ 不用薯条 bullet（`bullet-chips`），只用芝麻（`bullet-sesame`）和箭头（`bullet-arrow`）
- ✅ **最后一页必须是致谢页**（`endings/thankyou.svg`），无论什么场景都不能省略

## 生成规则（从实际项目中沉淀）

### 布局规则

1. **上 N 下 M 布局要两端对齐** — 当卡片分两行排列（如上 3 下 2），下面一行必须 `width:100%` 撑满，和上面一行两端对齐。不能用 `max-width:66%;margin:0 auto` 居中缩窄
2. **并列元素高度统一** — 同一行内的设备框/卡片/图片容器，高度必须一致。用 `align-items:stretch` 或共享固定 `height` 值
3. **容器内容要撑满，不留大量空白** — table/grid 容器设 `height:100%`，行高自动均分撑满
4. **容器和页面固定元素的间距** — slide 内容容器底部要留足间距（`margin-bottom:1vh`），不能和 `#hint`/`#page-num` 重叠
5. **内容少的网格不用 `1fr` 撑满** — 当卡片内容少、网格在 2 行以内时，行高用 `minmax(12vh, auto)` + `align-content:center`，不要用 `1fr 1fr` 平分全屏。同时给小卡片加图标（Lucide icon + `margin-bottom:3vh`）填充视觉空间，参考 Bento Grid 的数据卡片样式
6. **标题固定顶部，内容区域居中** — 需要垂直居中时，只对内容区域的 grid/flex 容器加 `align-content:center`，不要在 `.frame` 层加 `justify-content:center`（会连标题一起居中）
7. **替换文本后必须验证标签平衡** — 每次 strReplace 后检查 `<section>` 和 `</section>` 数量一致，防止闭合标签被吃掉导致 HTML 结构破损
8. **左右分栏右侧防裁切** — 左右结构（grid-template-columns 百分比或 fr）的右侧内容容易被 `.frame` 的 `overflow:hidden` 裁切。解决方案：① 两列比例之和不要超过 100%（如 `45% 50%` + `gap:2vw`，留出 gap 空间）；② 右侧有卡片/代码块等宽内容时，给 `.frame` 加 `overflow:visible`；③ 优先用 `1fr 1fr` 等比分配代替固定百分比；④ 左文右图版式固定用 `45% 50%`（两列+gap不超过100%），`<section>` 和 `.frame` 都加 `overflow:visible`，图片容器加 `height:52vh`
9. **全屏背景图用 `<img>` 而不是 `data-bg`** — 封面、总结页等需要全屏背景图的页面，用 `<img style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">` + 遮罩 `<div>`，不要用 `data-bg` + `::before` 伪元素。原因：`::before` 的 `z-index:-1` 在 ESC 缩略图模式下会被容器背景遮挡，导致背景图不可见
10. **Summary/总结页保留芝士条** — 总结页不加 `no-cheese`。`no-cheese` 只用于：封面、目录、章节封面、Q&A、致谢这 5 类页面
30. **封面标题超过 6 个字必须手动断行** — 封面 h1 加 `max-width:55vw`，当标题超过 6 个中文字时，用 `<br>` 在语义完整的词组边界处手动换行（如"餐厅数字员工<br>团队建设"），不要让浏览器自动在任意字符间断行。断行原则：保持每行语义完整，不拆词语

### 设备展示规则

11. **UI 图宽高比必须锁死** — 移动端 `aspect-ratio:375/812`，PC `aspect-ratio:1440/900`，不能被容器拉伸变形
12. **占位图和实际图的区域/比例/大小必须一致** — placeholder 和上传后的 img 共享同一个容器，容器尺寸由 `aspect-ratio` 决定，不能上传后变大变小
13. **移动端设备框用纯描边** — 不需要 notch/home 等装饰元素，直接 `border + border-radius` 即可

### 甘特图规则

14. **用纯 HTML table，不用 Frappe Gantt** — Frappe Gantt 的 SVG bar-label 不可控，文字经常被裁切。纯 HTML div 文字始终可见
15. **进度条内必须直接显示文字** — 任务名称 + 开始/结束日期必须在条上直接可见，不能只在 hover 气泡里
16. **文字颜色必须和底色有对比** — 深色条（红/黑/紫/棕）用白字 `#fff`，浅色条（金/绿/灰）用黑字 `#222`，在 task 数据中用 `textColor` 字段指定
17. **甘特图容器和表头规范** — 容器 `overflow:auto` 允许双向滚动；表头 `position:sticky;top:0;z-index:5` 固定；年份在月份上面（两行表头）；表头用灰底黑字 `background:var(--card-bg);color:var(--ink)`；任务名列右侧用 `border-right:1px solid #eee` 浅灰分隔线；容器内 `stopPropagation` 防手势冲突翻页
28. **今日竖线必须用列索引+日期比例定位，不用 getBoundingClientRect** — 甘特图通常不在第一页，页面加载时不可见，`getBoundingClientRect()` 返回 0 导致红线位置错误。正确做法：用 `cornerW + todayIdx * colW + colW * (dayOfMonth / daysInMonth)` 计算精确位置。同时在翻页钩子中暴露 `window._ganttPositionLine` 函数，翻到甘特图页时重新定位
29. **进度条颜色规范：已完成用彩色，未开始用灰色** — 已完成的任务（progress:100）保持各自的彩色（金/红/绿/紫等），未开始的任务（progress:0）统一用 `#dddddd` 灰色 + `textColor:'#222'`。不要用 progress 中间值（如 60%）制造拼色效果，只用 0 或 100

### 架构图规则

18. **箭头方向要明确语义** — 架构图的箭头方向要和数据流/调用关系一致，生成前先确认用户期望的方向

### 卡片规则

21. **2×2 矩阵行高用 `auto`，不用 `1fr`** — `grid-template-rows:1fr 1fr` 会让每行平分全屏高度，卡片显得很高很空。改用 `grid-template-rows:auto auto` + `align-content:center`，行高由内容决定，视觉更紧凑。

19. **内容少的卡片用紧凑三行结构** — 当卡片只有图标+标题+一行描述时，不要用 flex column + gap 大卡片模板（会撑得很空）。改用紧凑结构：icon `display:block;margin-bottom:1vh` → h3 `margin-bottom:.6vh` → p，padding 收到 `2vh 2vw`，不用 flex gap
20. **相邻正文页卡片样式必须轮换** — 一份 PPT 中如果有多页使用卡片布局，相邻的卡片页不能用同一种样式，否则观众会视觉疲劳。可用的卡片样式轮换池：A `灰底+顶部金/红条`、B `左金边（card-leftBorder）`、C `金底标题头（card-goldHeader）`、D `金色描边（card-outline）`、E `Pipeline 步骤（大编号+顶部金线）`、F `Do/Don't 卡片`。生成时按页面顺序从池中轮换选取，确保连续两页不重复。goldHeader 卡片的金底头部区域内，图标和标题也要遵循三行原则（icon 独占一行 → 标题独占一行 → 正文在白底区域）

### 图片上传区域规则

21. **自定义上传区域必须限制最大高度** — 用 `device-mockup` 做非设备框的图片上传区域时，必须给容器加 `max-height`（推荐 `62vh`）和固定 `height`，防止大图撑开容器导致整页溢出。上传 JS 里用 `img.style.cssText` 一次性覆盖模板默认的 `width:100%;height:100%;object-fit:cover`，改为 `max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain`
22. **上传后必须清理容器样式并居中图片** — 图片上传成功后，JS 里必须做三件事：① `screen.style.background='transparent'` 去掉深色占位背景；② 容器加 `display:flex;align-items:center;justify-content:center` 确保图片上下左右居中；③ 移除 `.device-placeholder` 元素。不做这三步会导致：背景色残留、图片贴顶不居中、占位文字和图片重叠
23. **上传区域必须标注支持格式和大小建议** — `device-placeholder` 内除了"点击上传图片"文字外，必须在下方用小字标注 `支持 JPG / PNG / SVG · 建议 < 500KB`。不要写 GIF——虽然 `readAsDataURL` 技术上能转 base64 GIF，但 GIF 文件通常几 MB，base64 后膨胀约 33%，嵌入单文件 HTML 不现实。格式提示用更小字号（`font-size:max(8px,.55vw)`）+ 半透明（`opacity:.5`），不抢视觉

### 图片持久化规则

24. **上传图片用 base64 嵌入 + 提示保存** — 模板的上传 JS 使用 `FileReader.readAsDataURL` 将图片转为 base64 Data URL 嵌入 `<img src>`，不依赖外部文件路径，分享时图片跟着 HTML 走。但 base64 只存在于 DOM 内存中，刷新即丢失。上传成功后必须用 `showToast` 提示用户"请 Ctrl+S 保存 HTML 以持久化"。注意：大图会显著增加 HTML 文件体积，建议用户上传前压缩图片（推荐 < 500KB）

### 大文件生成规则

25. **超长 HTML 必须分段写入并验证完整性** — 生成完整 PPT 时，HTML 通常超过 800 行，`fsWrite` / `strReplace` 单次写入容易因参数过长而失败（参数被截断为 null）。

    **≤ 11 页（主 agent 先尝试直接生成）**：
    ① 用 bash `head -n` / `tail -n` 把模板拆成 top（`<!-- SLIDES_HERE -->` 之前）和 bottom（之后），存到工作区临时文件（如 `项目/_top.html`、`项目/_bottom.html`）——注意：`/tmp` 路径可能被 `fsWrite` 权限拦截，必须用工作区内路径；
    ② 用 `fsWrite` 分 2-3 个文件写入 slides 内容（如 `项目/slides_part1.html`、`slides_part2.html`），每个文件控制在 150-200 行以内；
    ③ 用一条 `cat` 命令拼接：`cat _top.html slides_part1.html slides_part2.html _bottom.html > index.html`；
    ④ 清理临时文件。
    ⚠️ **失败降级**：如果主 agent 直接生成过程中出现任何一次失败（超时、写入截断、卡死无输出），**不要重试**，立即切换到 sub-agent 并行生成路径。不要在同一条路上浪费第二次机会。

    **≥ 12 页（sub-agent 并行生成）**：
    按 Step 4 的分包并行策略执行，每个 sub-agent 输出一个 `slides_packX.html`，主 agent 负责拼接。

    **拼接后必须验证**：
    ⑤ `<section>` 和 `</section>` 数量一致；
    ⑥ `<div id="deck">` 的 `</div>` 闭合标签在最后一个 `</section>` 之后、`<div id="nav">` 之前——分段拼接最容易丢失这个闭合标签，导致 nav 被包进 deck 内部，分页指示器只在部分页面显示；
    ⑦ 浏览器标题的 slide 总数是否正确；
    ⑧ 所有 `go(N)` 跳转页码是否和实际 section 顺序一致

### 翻页交互规则

27. **窗口 resize 必须重新定位当前页** — 拖拽浏览器边缘改变窗口宽度时，`translateX(-idx*100vw)` 中的 `vw` 会重新计算，但 transform 不会自动更新，导致画面跳到错误位置。template.html 必须监听 `resize` 事件，防抖 50ms 后重新执行定位，同时临时关闭 transition 避免动画：
```javascript
let resizeTO=null;
addEventListener('resize',()=>{clearTimeout(resizeTO);resizeTO=setTimeout(()=>{deck.style.transition='none';deck.style.transform=`translateX(${-idx*100}vw)`;setTimeout(()=>deck.style.transition='',50);},50);});
```

26. **触控板/滚轮翻页必须加冷却锁** — macOS 触控板的惯性滚动会连续触发多次 wheel 事件，导致一次滑动翻两页。template.html 的 wheel 事件处理必须包含 `wheelLock` 冷却机制：翻页后设 `wheelLock=true`，`setTimeout(()=>wheelLock=false, 800)` 冷却 800ms，期间所有 wheel 事件直接 `return` 忽略。不要修改这个冷却时间，800ms 是触控板惯性滚动尾巴和快速连续翻页手感的平衡点