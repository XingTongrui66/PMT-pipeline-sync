# 版式骨架库 · Layouts

19 种版式，每种都是完整可粘贴的 `<section>` 代码块。改文案和图片路径即可使用。

---

## ⚠️ Pre-flight 类名清单

以下类名必须在 `assets/template.html` 的 `<style>` 里存在。生成前 grep 确认：

```
h-hero / h-xl / h-lg / h-md / h-sm / lead / body / meta / meta-row / chrome
tbox / tbox-gray / tbox-gold-border / tbox-gold-bg / tbox-red
num-circle / num-gold / num-black / num-red
line-gold / line-black / line-red
stat-card / stat-nb / stat-label / stat-note / stat-unit
swatch / swatch-color / swatch-info / swatch-name / swatch-hex
do-card / dont-card / do-label / dont-label / contrast-box
font-card / font-sample / font-label / font-desc
no-cheese / frame
gantt-corner / gantt-year / gantt-month / gantt-month-today
gantt-task-name / gantt-cell / gantt-cell-today
gantt-bar / gantt-bar-progress / gantt-bar-name / gantt-bar-date / gantt-bar-pct
```

**不要发明新类名。** 需要自定义用 `style="..."` inline。

---

## PPT 结构模板

推荐页面顺序：

```
封面 → 目录 → Part 1 章节封面 → 正文页... → Part 2 章节封面 → 正文页...
→ 子章节封面 → 正文页... → 总结 → Q&A → 致谢
```

---


## 1. 封面 Cover
**分类**：开场 | **适用**：第 1 页

```html
<section class="slide cover" data-bg="covers/cover1.svg">
  <div class="frame" style="display:flex;flex-direction:column;justify-content:center;align-items:flex-start;min-height:80vh;gap:3.5vh">
    <h1 class="h-hero" style="font-size:7.5vw;max-width:55vw;word-break:keep-all;overflow-wrap:break-word">主标题</h1>
    <h2 style="font-family:var(--font-en);font-weight:700;font-size:2.8vw;background:var(--brand);color:var(--ink);padding:.5vh 1.4vw;width:fit-content">English Subtitle</h2>
    <p class="lead" style="max-width:55vw">一句话描述</p>
    <div class="meta-row" style="margin-top:2vh"><span>部门</span><span>·</span><span>时间</span></div>
  </div>
</section>
```

**约束**：用 `cover` 类，不用 `hero dark`。没有 `.chrome`。

**封面可选样式**（修改 `data-bg` 属性即可切换）：
- `covers/cover1.svg` — 门店实拍背景（默认）
- `covers/cover2.svg` — 简洁矢量图形，白底+金色装饰
- `covers/cover3.svg` — 丰富矢量图形，更多品牌元素装饰

---

---

## 2. 目录 Agenda
**分类**：导航 | **适用**：第 2 页

```html
<section class="slide light no-cheese" style="padding:0;display:grid;grid-template-columns:46% 54%">
  <div style="position:relative;padding:6vh 3vw 6vh 5vw;display:flex;flex-direction:column;justify-content:center;gap:3.5vh">
    <div style="position:absolute;left:calc(5vw + 1.8vw);top:0;bottom:0;width:2px;background:var(--brand)"></div>
    <a href="javascript:go(N)" style="display:flex;align-items:center;gap:1.4vw;text-decoration:none;color:inherit;border-radius:8px;padding:.6vh .8vw;margin:-.6vh -.8vw;transition:background .2s" onmouseenter="this.style.background='var(--card-bg)'" onmouseleave="this.style.background='transparent'">
      <div style="width:3.6vw;height:3.6vw;border-radius:50%;border:2px solid var(--brand);background:#fff;display:flex;align-items:center;justify-content:center;font-family:var(--font-en);font-weight:700;font-size:max(14px,1.15vw);position:relative;z-index:1;flex-shrink:0">1</div>
      <div><div style="font-family:var(--font-zh);font-weight:700;font-size:2vw">章节名</div><div style="font-family:var(--font-zh);font-size:max(14px,1.15vw);opacity:.65;margin-top:.3vh">描述</div></div>
    </a>
    <!-- 重复 2-N 项... -->
  </div>
  <div style="position:relative;overflow:hidden">
    <img src="decor/chips.svg" style="height:100vh;width:auto;position:absolute;top:0;right:0">
  </div>
</section>
```

**拓展**：2-6 项，修改 `go(N)` 的页码。

---

---

## 3. 章节封面 Part
**分类**：章节 | **适用**：每个 Part 开头

```html
<section class="slide light no-cheese" style="padding:0;display:grid;grid-template-columns:60% 40%">
  <div style="position:relative;overflow:hidden">
    <img src="bg/Store1.svg" style="width:100%;height:100%;object-fit:cover;object-position:center">
  </div>
  <div style="padding:6vh 4vw;display:flex;flex-direction:column;justify-content:center">
    <div style="font-family:var(--font-en);font-weight:700;font-size:12vw;line-height:.9;color:var(--brand);letter-spacing:-.03em">Part 1</div>
    <h2 style="font-family:var(--font-en);font-weight:700;font-size:4.8vw;line-height:1.1;margin-top:2vh">章节标题</h2>
  </div>
</section>
```

**拓展**：左图右文 ↔ 右图左文，交换 grid 两列顺序。

---

---

## 4. 子章节封面
**分类**：章节 | **适用**：Part 内的子分区

```html
<section class="slide light no-cheese" style="padding:0;display:flex;flex-direction:column">
  <div style="flex:0 0 55%;position:relative;overflow:hidden">
    <img src="bg/Store3.svg" style="width:100%;height:100%;object-fit:cover;object-position:center">
    <div style="position:absolute;inset:0;background:linear-gradient(to bottom,transparent 50%,rgba(0,0,0,.5) 100%)"></div>
    <div style="position:absolute;bottom:3vh;left:5vw;z-index:1;font-family:var(--font-en);font-weight:900;font-size:8vw;color:var(--brand);line-height:.85;letter-spacing:-.03em">#1.1</div>
  </div>
  <div style="flex:1;padding:3vh 5vw;display:flex;flex-direction:column;justify-content:center">
    <h2 style="font-family:var(--font-en);font-weight:700;font-size:4.8vw;line-height:1.1">子章节标题</h2>
    <p style="font-size:max(14px,1.15vw);opacity:.55;margin-top:1.5vh;max-width:60vw">描述</p>
  </div>
</section>
```

**拓展**：编号 #1.1 ~ #N.N。

---

---

## 5. 3 列 Pillar
**分类**：并列 | **适用**：三大优势/三个阶段/三个产品

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh">
    <h2 class="h-xl" style="margin-bottom:2.5vh">页面标题</h2>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2vw;flex:1;align-items:stretch;align-content:center">
      <div style="background:var(--card-bg);border-radius:12px;padding:3vh 2vw;display:flex;flex-direction:column;gap:1.5vh;position:relative;overflow:hidden">
        <div style="position:absolute;top:0;left:0;right:0;height:4px;background:var(--brand)"></div>
        <div style="width:3.2vw;height:3.2vw;border-radius:10px;background:var(--brand);display:flex;align-items:center;justify-content:center;margin-top:.5vh">
          <i data-lucide="icon-name" style="width:1.8vw;height:1.8vw;stroke:var(--ink);stroke-width:2"></i>
        </div>
        <h3 style="font-weight:700;font-size:max(16px,1.6vw)">标题</h3>
        <p style="font-size:max(14px,1.15vw);opacity:.55;line-height:1.6">描述</p>
        <div style="font-family:var(--font-en);font-weight:900;font-size:3.2vw;color:var(--brand);margin-top:auto;line-height:1">数字</div>
      </div>
      <!-- 重复 2-3 个卡片... -->
    </div>
  </div>
</section>
```

**拓展**：2-4 列，改 `repeat(N,1fr)`。超过 4 列拆页。

**约束**：`align-items:stretch` 等高 + `align-content:center` 居中。

---

---

## 6. 2×2 矩阵
**分类**：并列 | **适用**：象限分析/渠道矩阵/SWOT

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh">
    <h2 class="h-xl" style="margin-bottom:2.5vh">页面标题</h2>
    <div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto;gap:1.5vw;flex:1;align-content:center">
      <div style="background:var(--card-bg);border-radius:10px;padding:2.5vh 2vw;display:flex;flex-direction:column;justify-content:space-between;border-left:4px solid var(--brand)">
        <div>
          <div style="font-family:var(--font-en);font-weight:900;font-size:3.8vw;line-height:1;color:var(--brand)">35%</div>
          <h3 style="font-weight:700;font-size:max(16px,1.5vw);margin-top:1.2vh">标题</h3>
          <!-- bullet 列表 -->
        </div>
        <div style="display:flex;gap:.6vw;margin-top:1.5vh">
          <span style="background:var(--brand);border-radius:3px;padding:.3vh .5vw;font-size:max(9px,.6vw);color:var(--ink)">标签</span>
        </div>
      </div>
      <!-- 重复 3 个卡片... -->
    </div>
  </div>
</section>
```

**拓展**：可扩展 3×2。

---

---

## 7. 左文右图（通用正文页）
**分类**：通用 | **适用**：任何需要左右分栏的正文页

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw;overflow:visible">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh;overflow:visible">
    <h2 class="h-xl" style="margin-bottom:2vh">页面标题</h2>
    <div style="display:grid;grid-template-columns:45% 50%;gap:3vw;flex:1;align-items:center">
      <div style="display:flex;flex-direction:column;gap:2vh">
        <p class="lead">引语</p>
        <p style="font-size:max(14px,1.15vw);opacity:.6;line-height:1.6">正文</p>
      </div>
      <div style="border-radius:12px;overflow:hidden;height:52vh">
        <img src="bg/Store1.svg" style="width:100%;height:100%;object-fit:cover;display:block">
      </div>
    </div>
  </div>
</section>
```

**拓展**：左文右图 ↔ 右图左文，调整 grid 列比例。

**关键约束**：
- `<section>` 和 `.frame` 都必须加 `overflow:visible`，否则右侧图片圆角会被裁切
- grid 列比例用 `45% 50%`（两列之和 + gap 不超过 100%），不用 `45% 55%`
- 图片容器加固定 `height:52vh`，防止图片撑破布局

---

---

## 8. 对比表格 Table
**分类**：通用 | **适用**：功能对比/方案对比/规格参数

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh">
    <h2 class="h-xl" style="margin-bottom:2.5vh">页面标题</h2>
    <div style="flex:1;display:flex;flex-direction:column;justify-content:center">
      <table style="width:100%;border-collapse:collapse;font-size:max(13px,1.1vw)">
        <thead>
          <tr style="background:#FFF6DD;border-bottom:2px solid var(--brand)">
            <th style="padding:1.5vh 1.5vw;text-align:left;font-weight:700;color:#222;border-radius:8px 0 0 0">维度</th>
            <th style="padding:1.5vh 1.5vw;text-align:left;font-weight:700;color:#222">方案 A</th>
            <th style="padding:1.5vh 1.5vw;text-align:left;font-weight:700;color:#222;border-radius:0 8px 0 0">方案 B</th>
          </tr>
        </thead>
        <tbody>
          <tr style="border-bottom:1px solid var(--border);height:7vh">
            <td style="padding:1.5vh 1.5vw;font-weight:600">行标题</td>
            <td style="padding:1.5vh 1.5vw;opacity:.7">内容</td>
            <td style="padding:1.5vh 1.5vw">内容</td>
          </tr>
          <tr style="border-bottom:1px solid var(--border);height:7vh">
            <td style="padding:1.5vh 1.5vw;font-weight:600">行标题</td>
            <td style="padding:1.5vh 1.5vw;opacity:.7">内容</td>
            <td style="padding:1.5vh 1.5vw">内容</td>
          </tr>
          <!-- 重复更多行... 最后一行用金线收尾 ↓ -->
          <tr style="border-bottom:1px solid var(--brand);height:7vh">
            <td style="padding:1.5vh 1.5vw;font-weight:600">行标题</td>
            <td style="padding:1.5vh 1.5vw;opacity:.7">内容</td>
            <td style="padding:1.5vh 1.5vw">内容</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
```

**配色规范**：
- 表头背景 `#FFF6DD`（浅金），文字 `#222`，底部 `2px solid var(--brand)` 金线
- 表头左上角 `border-radius:8px 0 0 0`，右上角 `0 8px 0 0`
- 正文行白底，不用斑马纹灰底
- 每行固定 `height:7vh` 保证等高
- 行分隔线 `1px solid var(--border)`
- **最后一行**底部用 `1px solid var(--brand)` 品牌金线收尾
- 可用 `tbox-gold-bg` 标签高亮关键单元格

**拓展**：2-4 列，5-8 行。超过 8 行建议拆页。

---

## 9. 全屏图 + 底部卡片
**分类**：版式 | **适用**：数据总览/品牌展示

```html
<section class="slide light no-cheese" style="padding:0;position:relative">
  <img src="bg/Store4.svg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  <div style="position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.45) 0%,rgba(0,0,0,.75) 100%)"></div>
  <div style="position:absolute;top:22vh;left:0;right:0;text-align:center;z-index:1">
    <div style="font-family:var(--font-en);font-weight:900;font-size:8vw;color:var(--brand);line-height:.9">8,000+</div>
    <h1 style="font-family:var(--font-zh);font-weight:700;font-size:3.6vw;color:#fff;margin-top:1.5vh">标题</h1>
  </div>
  <div style="position:absolute;bottom:18vh;left:5vw;right:5vw;display:grid;grid-template-columns:repeat(3,1fr);gap:1.2vw;z-index:1">
    <div style="background:rgba(255,255,255,.9);backdrop-filter:blur(8px);border-radius:10px;padding:2.5vh 1.8vw">
      <div style="font-family:var(--font-en);font-weight:900;font-size:3.2vw;line-height:1;color:var(--brand)">数字</div>
      <div style="font-weight:700;font-size:max(14px,1.15vw);margin-top:.8vh">标题</div>
    </div>
    <!-- 重复 2-3 个卡片... -->
  </div>
</section>
```

**拓展**：2-4 个底部卡片。

---

---

## 10. 设备展示 PC
**分类**：版式 | **适用**：桌面端 UI 展示

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh">
    <h2 class="h-xl" style="margin-bottom:2vh">桌面端界面</h2>
    <div style="display:grid;grid-template-columns:35% 65%;gap:3vw;flex:1;align-items:center;min-height:0">
      <div style="display:flex;flex-direction:column;gap:2vh">
        <h3 style="font-family:var(--font-en);font-weight:700;font-size:2.8vw">Desktop Experience</h3>
        <p style="font-size:max(14px,1.15vw);opacity:.6;line-height:1.6">描述</p>
      </div>
      <div style="display:flex;justify-content:center;align-items:center;overflow:visible;padding:12px">
        <img src="ui-placeholder/pc.svg" style="max-width:calc(100% - 24px);max-height:50vh;display:block;border-radius:20px;box-shadow:0 0 0 10px #222">
      </div>
    </div>
  </div>
</section>
```

**拓展**：左文右图 ↔ 右图左文。设备展示页 slide 加 `overflow:visible`。

---

---

## 11. 设备展示 Mobile
**分类**：版式 | **适用**：移动端 UI 展示

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw;overflow:visible">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh;overflow:visible">
    <h2 class="h-xl" style="margin-bottom:2vh">移动端界面</h2>
    <div style="display:grid;grid-template-columns:35% 65%;gap:3vw;flex:1;align-items:center;min-height:0">
      <div style="display:flex;flex-direction:column;gap:2vh">
        <h3 style="font-family:var(--font-en);font-weight:700;font-size:2.8vw">Mobile Experience</h3>
        <p style="font-size:max(14px,1.15vw);opacity:.6;line-height:1.6">描述</p>
      </div>
      <div style="display:flex;justify-content:center;align-items:center;gap:4vw">
        <img src="ui-placeholder/mobile.svg" style="height:52vh;width:auto;display:block;border-radius:30px;box-shadow:0 0 0 10px #222">
        <img src="ui-placeholder/mobile.svg" style="height:52vh;width:auto;display:block;border-radius:30px;box-shadow:0 0 0 10px #222">
      </div>
    </div>
  </div>
</section>
```

**拓展**：1-3 个手机。slide 必须 `overflow:visible`。

---

---

## 12. 图表页 Chart
**分类**：数据 | **适用**：数据可视化

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh">
    <h2 class="h-xl" style="margin-bottom:2vh">页面标题</h2>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:2vw;flex:1">
      <div style="display:flex;flex-direction:column">
        <div class="h-sm" style="opacity:.6;margin-bottom:1vh">图表名</div>
        <div style="flex:1;position:relative;min-height:0;max-height:54vh;overflow:hidden"><canvas id="chart-id"></canvas></div>
      </div>
      <!-- 重复 2-3 列... -->
    </div>
  </div>
</section>
```

**拓展**：1-3 列，Chart.js 6 种图表类型任意组合。

---

---

## 13. Bento Grid
**分类**：数据 | **适用**：数据看板/产品介绍

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh">
    <h2 class="h-xl" style="margin-bottom:2vh">页面标题</h2>
    <div style="display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:1fr 1fr;gap:1vw;flex:1;min-height:0">
      <!-- 左大图 2×2 -->
      <div style="grid-column:1/3;grid-row:1/3;border-radius:10px;overflow:hidden;position:relative">
        <img src="bg/Store1.svg" style="width:100%;height:100%;object-fit:cover">
      </div>
      <!-- 右侧 4 个小卡片 + 底部 2 个横跨卡片 -->
    </div>
  </div>
</section>
```

**拓展**：多种格子组合（3×2、4×2、2×3）。

---

---

## 14. 时间线 Timeline
**分类**：数据 | **适用**：里程碑/发展历程

```html
<section class="slide light" style="padding:6vh 5vw 0 5vw;position:relative;overflow:hidden">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:1vh;position:relative;z-index:1">
    <h2 class="h-xl" style="margin-bottom:2vh">页面标题</h2>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3vw;flex:1;align-items:end;padding-bottom:0">
      <div style="display:flex;flex-direction:column;align-items:flex-start">
        <div style="padding-left:1.8vw;margin-bottom:1.5vh">
          <i data-lucide="icon" style="width:2.4vw;height:2.4vw;stroke:var(--brand);stroke-width:1.8;margin-bottom:1.2vh;display:block"></i>
          <div style="font-family:var(--font-en);font-weight:900;font-size:max(24px,3.2vw)">年份</div>
          <div style="font-weight:600;font-size:max(16px,1.6vw);margin-top:.8vh">标题</div>
          <div style="font-size:max(13px,1.1vw);opacity:.55;margin-top:.4vh">描述</div>
        </div>
        <div style="width:3px;margin-left:1.8vw;height:32vh;background:linear-gradient(to bottom,#ddd,transparent)"></div>
      </div>
      <!-- 重复，height 递增：32vh → 42vh → 52vh -->
    </div>
  </div>
  <div style="position:absolute;bottom:0;left:0;right:0;height:42%;z-index:0;overflow:hidden">
    <img src="bg/mountain.svg" style="width:100%;height:100%;object-fit:cover;object-position:top center">
  </div>
</section>
```

**拓展**：2-5 列，竖线高度按列数等差递增。

---

---

## 15. 路线图 Roadmap
**分类**：版式 | **适用**：项目规划/产品路线图

4 层结构：箭头阶段 → 目标 bullet → 任务卡片 → 进度条。详见 components.md 的完整代码。

**拓展**：3-6 个阶段，修改 `repeat(N,1fr)`。

---

---

## 16. 甘特图 Gantt（纯 HTML 版）
**分类**：数据 | **适用**：项目排期

> 纯 HTML/CSS table 实现，不依赖 Frappe Gantt。文字始终可见，容器可滚动，表头 sticky 固定。

### Slide 骨架

```html
<section class="slide light" style="padding:6vh 5vw 6vh 5vw">
  <div class="chrome"><div>标题</div></div>
  <div class="frame" style="padding-top:0">
    <h2 class="h-xl" style="margin-bottom:1vh">页面标题</h2>
    <div id="gantt-container" style="flex:1;overflow:auto;border-radius:8px;border:1px solid var(--border);position:relative;min-height:0;margin-bottom:1vh">
      <table id="gantt-table" style="width:100%;border-collapse:collapse;table-layout:fixed;height:100%">
        <thead>
          <tr id="gantt-year-row">
            <th rowspan="2" class="gantt-corner">任务名称</th>
          </tr>
          <tr id="gantt-month-row"></tr>
        </thead>
        <tbody id="gantt-body"></tbody>
      </table>
      <!-- 今日竖线 -->
      <div id="gantt-today-line"></div>
    </div>
  </div>
</section>
```

### 必须的 CSS（加到 `<style>` 块末尾）

```css
/* ===== 甘特图样式 ===== */
#gantt-container { overflow: auto; position: relative; }
#gantt-table { height: 100%; }
#gantt-table thead { position: sticky; top: 0; z-index: 5; }
.gantt-corner { width: 120px; min-width: 120px; padding: 0 10px; text-align: left; vertical-align: middle;
  font-family: var(--mono); font-size: max(9px,.65vw); letter-spacing: .12em; text-transform: uppercase;
  font-weight: 500; background: var(--card-bg); color: #888; border: none; }
.gantt-year { padding: 6px 0; text-align: center; font-family: var(--font-en); font-weight: 800;
  font-size: max(12px,.85vw); letter-spacing: .05em; background: var(--card-bg); color: var(--ink); border: none; }
.gantt-month { padding: 5px 2px; text-align: center; font-family: var(--mono); font-size: max(9px,.6vw);
  font-weight: 500; color: #888; background: var(--card-bg); border: none; }
.gantt-month-today { color: var(--accent) !important; font-weight: 700 !important; }
.gantt-task-name { padding: 0 10px; font-weight: 600; font-size: max(10px,.72vw); white-space: nowrap;
  border-bottom: 1px solid #f0f0f0; background: #fff; position: sticky; left: 0; z-index: 2;
  border-right: 1px solid #eee; }
.gantt-cell { border-bottom: 1px solid #f0f0f0; border-right: 1px solid #f8f8f8; vertical-align: middle; }
.gantt-cell-today { background: rgba(219,0,7,.04); }
.gantt-bar { border-radius: 4px; height: 70%; min-height: 22px; display: flex; align-items: center;
  padding: 0 8px; gap: 4px; position: relative; overflow: visible; white-space: nowrap; }
.gantt-bar-progress { position: absolute; left: 0; top: 0; bottom: 0; background: rgba(0,0,0,.15);
  border-radius: 4px 0 0 4px; pointer-events: none; }
.gantt-bar-name { position: relative; z-index: 1; font-family: var(--font-zh); font-size: max(9px,.62vw);
  font-weight: 600; }
.gantt-bar-date { position: relative; z-index: 1; font-family: var(--mono); font-size: max(8px,.55vw);
  opacity: .7; margin-left: auto; }
.gantt-bar-pct { position: relative; z-index: 1; font-family: var(--mono); font-size: max(8px,.55vw);
  opacity: .6; margin-left: 2px; }
#gantt-today-line { position: absolute; top: 0; bottom: 0; width: 2px; background: var(--accent);
  z-index: 4; pointer-events: none; opacity: .6; }
#gantt-today-line::before { content: '▼'; position: absolute; top: 0; left: 50%; transform: translateX(-50%);
  font-size: 8px; color: var(--accent); line-height: 1; }
```

### 必须的 JS（加到 `</body>` 前）

渲染脚本见 components.md「纯 HTML 甘特图」章节。

**约束**：
- 容器内 `stopPropagation` 防手势冲突
- `overflow:auto` 允许双向滚动
- 表头 `position:sticky;top:0` 固定
- 任务名列 `position:sticky;left:0` 固定
- 行高自动撑满容器（`table height:100%`）
- 进度条内文字颜色需根据 bar 底色手动指定 `textColor`

**拓展**：修改 tasks 数组和月份范围即可适配不同项目。

---

---

## 17. 总结页 Summary
**分类**：收尾 | **适用**：倒数第 3 页

```html
<section class="slide hero dark" data-bg="bg/Store1.svg">
  <div class="chrome"><div>Summary · 总结</div></div>
  <div class="frame" style="display:grid;gap:6vh;align-content:center;min-height:80vh;position:relative;z-index:2">
    <h1 class="h-hero" style="font-size:7vw;color:var(--paper);line-height:1.15">金句标题</h1>
    <p class="lead" style="max-width:50vw;color:var(--paper);opacity:.75">描述</p>
    <div class="meta-row" style="color:var(--paper)"><span>部门</span><span>·</span><span>时间</span></div>
  </div>
</section>
```

---

---

## 18. Q&A
**分类**：收尾 | **适用**：倒数第 2 页

```html
<section class="slide light no-cheese" style="padding:0;position:relative">
  <img src="endings/qa.svg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
  <div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;position:relative;z-index:1">
    <h1 style="font-family:var(--font-en);font-weight:700;font-size:10vw;color:var(--accent);letter-spacing:-.02em">Q&A</h1>
  </div>
</section>
```

---

---

## 19. 致谢 Thank You
**分类**：收尾 | **适用**：最后一页

```html
<section class="slide light no-cheese" style="padding:0;position:relative">
  <img src="endings/thankyou.svg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
</section>
```

---

