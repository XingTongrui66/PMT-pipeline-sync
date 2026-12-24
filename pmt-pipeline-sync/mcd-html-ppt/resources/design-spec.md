# 设计规范 · Design Spec

## 字体规范

### 字体家族

| 用途 | 字体 | CSS 变量 |
|---|---|---|
| 中文 | PingFang SC / Microsoft YaHei | `--font-zh` |
| 英文 | Calibri / Trebuchet MS | `--font-en` |
| 英文标题 | Arial Black / Calibri | `--font-title-en` |
| 等宽 | IBM Plex Mono | `--mono` |

### 字号层级

| 类名 | 字号 | 字重 | 用途 |
|---|---|---|---|
| `.h-hero` | 8vw | 900 | 页面大标题（封面/幕封） |
| `.h-xl` | 3.6vw | 700 | 内容页标题 |
| `.h-lg` | 2.8vw | 700 | 区块标题 |
| `.h-md` | 2.2vw | 600 | 小标题 |
| `.h-sm` | 1.6vw | 600 | 分区标签 |
| `.lead` | 1.4vw | 400 | 引语文字 |
| `.body` | max(14px,1.15vw) | 400 | 正文 |
| `.meta` | max(11px,.85vw) | — | 元数据标签 |
| `.chrome` | max(11px,.78vw) | — | 顶栏/提示 |

### 行高三段式规范

行高按内容密度分三档，不要全局统一用 `1.5`：

| 档位 | 值 | 适用场景 |
|------|----|---------| 
| 紧凑标题 | `1.1 – 1.25` | `.h-hero`、`.h-xl`、章节封面大字、封面副标题 |
| 密排正文 | `1.35 – 1.45` | 卡片内说明文字、`.h-md`、`.h-sm`、bullet 列表 |
| 阅读正文 | `1.5 – 1.6` | `.body`、`.lead`、长段落、表格单元格 |

```css
/* 对应 CSS 写法 */
.h-hero, .h-xl          { line-height: 1.15; }
.h-lg, .h-md, .h-sm     { line-height: 1.35; }
.body, .lead            { line-height: 1.55; }
.meta, .chrome          { line-height: 1.4;  }
```

> ⚠️ 不要在卡片内容少时用 `line-height:1.8` 撑高度——应该用 `padding` 或 `gap` 控制间距，行高只管文字本身的疏密。

### 全局默认

- 中文用 `--font-zh`，英文用 `--font-en`，元数据用 `--mono`
- 行高按上方三段式规范，不统一设 `1.5`

---

## 配色规范

### 主色板

| 名称 | HEX | CSS 变量 | 用途 |
|---|---|---|---|
| 麦当劳金 | `#FFBC0D` | `--brand` | 品牌主色，强调色块/装饰线 |
| 麦当劳红 | `#DB0007` | `--accent` | 点缀色，警告/重要标记 |
| 生菜绿 | `#96BC46` | `--success` | 成功/正向指标 |
| 正文黑 | `#222222` | `--ink` | 主文字色 |
| 卡片灰 | `#F6F6F6` | `--card-bg` | 卡片/区块背景 |
| 辅助灰 | `#666666` | — | 次要文字（opacity:.7） |
| 边框灰 | `#DDDDDD` | `--border` | 分隔线/边框 |
| 背景白 | `#FFFFFF` | `--paper` | 页面背景 |

### 图表扩展色

| 名称 | HEX | 用途 |
|---|---|---|
| 纸袋褐 | `#C2935C` | accent3，图表第 3 色 |
| 奶昔大哥紫 | `#68639F` | accent5，图表第 5 色 |
| 托盘灰 | `#8E95A1` | accent6，图表第 6 色 |
| 麦旋风蓝 | `#006BAE` | accent7，图表第 7 色 |

### 色彩比例

- 70% 白色（留白主体）
- 20% 麦当劳金（hero 页/强调/装饰线）
- 10% 麦当劳红（点缀/callout 边框）

### 配色 Don't / Do

##### Don't
在金色背景（`--brand` / `#FFBC0D`）上用白色文字。
> 原因：金色亮度高（L≈75），白色对比度仅约 1.3:1，完全不可读。

##### Do
金色背景上一律用黑色文字 `#222`，对比度约 8:1，符合 WCAG AA。

---

##### Don't
在浅色背景上直接用金色文字（如 `color: var(--brand)`）。
> 原因：金色 `#FFBC0D` 在白底上对比度约 1.7:1，远低于 4.5:1 的最低标准。

##### Do
金色只用于**背景色块、装饰线、边框**，文字颜色用 `--ink`（`#222`）或 `--accent`（`#DB0007`）。

---

##### Don't
使用明显渐变色（`linear-gradient` 多色渐变）作为卡片或区块背景。
> 原因：渐变色在投影仪/低亮度屏幕上对比度损失严重，且与麦当劳品牌的扁平风格不符。

##### Do
背景用纯色（白 / 卡片灰 / 品牌金 / 品牌红），需要层次感时用边框或阴影区分。

---

##### Don't
用 `opacity` 降低文字颜色（如 `color:#222; opacity:.4`）。
> 原因：`opacity` 会同时影响背景和子元素，导致卡片整体半透明，不是只改文字色。

##### Do
次要文字用具体的灰色值，如 `color:#666` 或 `color:var(--stone, #87867F)`，不用 opacity。

---

##### Don't
用 `aspect-ratio` 控制网格内图片容器的高度。
> 原因：`aspect-ratio` 在 grid/flex 容器内会被拉伸覆盖，导致图片变形或容器撑破布局。

##### Do
网格内图片容器用固定 `height: Nvh`，图片用 `object-fit: cover`。

---

##### Don't
在金色背景的 `card-goldHeader` 头部区域内把图标和标题写在同一行。
> 原因：金底空间有限，图标+标题挤在一行会导致文字截断或视觉拥挤。

##### Do
金底头部遵循三行结构：图标独占一行 → 标题独占一行 → 正文在白底区域。

---

##### Don't
用 `emoji` 作为列表图标或装饰元素。
> 原因：emoji 在不同操作系统/浏览器渲染差异大，投影时可能显示为方块或乱码。

##### Do
用 Lucide 图标（`<i data-lucide="xxx">`），或品牌 bullet SVG（`bullet-sesame` / `bullet-arrow`）。

---

##### Don't
修改 `:root` 里的主题色变量（`--brand`、`--accent`、`--ink` 等）。
> 原因：主题色是全局约束，局部修改会导致整份 PPT 配色不一致。

##### Do
需要局部特殊色时，用 `inline style` 直接写在元素上，不改 `:root`。

### 表格配色规范

| 元素 | 样式 |
|---|---|
| 表头背景 | `#FFF6DD`（浅金） |
| 表头文字 | `#222` |
| 表头底部线 | `2px solid var(--brand)` 金线 |
| 表头圆角 | 左上 `border-radius:8px 0 0 0`，右上 `0 8px 0 0` |
| 正文行背景 | 白底，不用斑马纹灰底 |
| 正文行高 | 固定 `height:7vh` 保证等高 |
| 行分隔线 | `1px solid var(--border)` |
| 最后一行底部 | `1px solid var(--brand)` 品牌金线收尾 |
| 高亮单元格 | 可用 `tbox-gold-bg` 标签 |

---

## 间距规范

| 属性 | 值 | 说明 |
|---|---|---|
| slide padding | `6vh 5vw 6vh 5vw` | 全局默认 |
| 并列卡片 | `align-items:stretch; align-content:center` | 等高 + 居中 |
| bullet 图标 | `margin-top:.4vh` | 和文字首行对齐 |
| 设备框描边 | `box-shadow:0 0 0 10px #222; border-radius:30px` | 贴合图片 |

---

## 背景规范

- 正文页：白底 `light`
- 章节封面/总结：背景图 `hero dark` 或 `hero light`
- 不用纯黑底正文页
- 芝士条：默认显示，加 `no-cheese` 类隐藏
- `overflow:hidden` 在 `.frame` 上，设备展示页需要 `overflow:visible`

---

## AI 速查决策表

遇到设计问题时，先查这张表。表里没有的，回到上方规范找第一原则。

| 遇到这个问题 | 这样解决 |
|-------------|---------|
| 需要强调一个数字 | 用 `color:var(--brand)` 金色 + `.h-xl` 字号，不加粗 |
| 需要分隔两个区块 | `border-top: 2px solid var(--brand)` 金线，或 `border-top: 1px dashed var(--border)` 虚线 |
| 需要引用/callout | 左侧 `border-left: 3px solid var(--accent)` 红线 + 背景 `#FFF6F6` |
| 需要标注次要信息 | `color:#666; font-size:max(11px,.85vw)` 用 `.meta` 类 |
| 卡片内容少、视觉空 | 加 Lucide 图标（`margin-bottom:1vh`）+ 收紧 padding 到 `2vh 2vw` |
| 卡片内容多、要截断 | 容器加 `overflow:hidden`，文字加 `display:-webkit-box; -webkit-line-clamp:3` |
| 两列宽度分配 | 左文右图固定用 `45% 50%`（两列+gap不超过100%） |
| 上N下M卡片对齐 | 下排卡片加 `width:100%`，不用 `max-width` 居中缩窄 |
| 需要代码块 | `background:var(--card-bg); border:1px solid var(--border); border-radius:6px; font-family:var(--mono); padding:1.5vh 1.5vw` |
| 需要标签/tag | 用 `.meta` + `background:#FFF6DD; border-radius:4px; padding:.2vh .6vw`（浅金底） |
| 需要步骤编号 | 用 `.num-circle`（黑底白字）或 `.num-gold`（金底黑字），不用纯文字数字 |
| 图片容器高度 | 用 `height:Nvh`，不用 `aspect-ratio`（网格内会变形） |
| 设备框移动端 | `border: 10px solid #222; border-radius: 30px`，不加 notch 装饰 |
| 设备框 PC 端 | `border: 8px solid #222; border-radius: 12px` |
| 背景图全屏铺满 | 用 `<img style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">` + 遮罩 div，不用 `data-bg` + `::before` |
| 需要分隔线 | `<hr style="border:none;border-top:1px solid var(--border);margin:2vh 0">` |
| 需要进度/占比展示 | 用 `background:linear-gradient(to right, var(--brand) N%, var(--card-bg) N%)` 单行进度条 |
| 相邻卡片页样式重复 | 按 A→B→C→D→E→F 轮换，参考 design-spec.md 卡片样式分配 |
| 甘特图文字被裁切 | 用纯 HTML table，不用 Frappe Gantt SVG |
| 翻页时内容跳动 | 检查是否有 `position:absolute` 元素超出 `.frame` 边界，加 `overflow:hidden` |
| 需要对比两个方案 | 用左右分栏 + 顶部色条区分（左金右红，或左灰右金） |
| 封面/章节页背景图不显示 | 改用 `<img>` 绝对定位，不用 CSS `background-image` |
