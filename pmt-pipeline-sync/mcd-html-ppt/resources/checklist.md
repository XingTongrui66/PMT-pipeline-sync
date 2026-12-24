# 质量检查清单 · Checklist

每一条都是真实踩坑总结。生成前通读，生成后逐项自检。

---

## 🔴 P0 · 必须过

### 0. 类名预检（最重要）

**现象**：样式全崩——标题变小、卡片挤成一团、布局错乱。

**根因**：layouts.md 的骨架用了类名，但 template.html 的 `<style>` 里没定义。

**做法**：生成前必须 Read `assets/template.html`，确认所有类名存在。常见类：
`h-hero / h-xl / h-lg / h-md / h-sm / lead / body / meta / chrome / tbox / tbox-gray / tbox-gold-border / tbox-gold-bg / num-circle / line-gold / line-black / line-red / stat-card / stat-nb / stat-label / stat-note / swatch / no-cheese`

### 1. Slide 总数验证

**现象**：最后几页消失，翻不到。

**根因**：某个 `<section>` 里多了一个 `</div>`，导致 `</section>` 提前关闭了 `#deck` 容器。

**做法**：生成后检查浏览器标签页标题显示的 slide 数量，和实际 section 数量对比。

### 2. overflow:hidden 裁切

**现象**：设备框、图片被裁掉一部分。

**根因**：`.frame` 有 `overflow:hidden`，`box-shadow` 或超出内容被裁。

**做法**：
- 设备展示页的 slide 加 `overflow:visible`
- `.frame` 也加 `overflow:visible`
- 图片用 `max-width:calc(100% - 24px)` 留描边空间

### 3. 底部重叠

**现象**：正文内容和左下角 `#hint` 重叠。

**根因**：内容超出 `.frame` 可用高度。

**做法**：
- slide `padding-bottom:6vh`
- `.frame` 有 `overflow:hidden` 兜底
- 内容多的页面减少间距或拆页

### 4. 图片比例

**现象**：图片撑破容器或变形。

**做法**：
- 用 `height:Nvh` 固定高度，不用 `aspect-ratio`（网格内）
- 单张图可用 `max-height:Nvh; width:auto`
- `object-fit:cover; object-position:top center`（只裁底部）

### 5. 甘特图手势冲突

**现象**：在甘特图上左右滑动，触发了翻页。

**做法**：甘特图容器内 `stopPropagation` 拦截 wheel/touch 事件。

### 6. deck 闭合标签验证

**现象**：分页指示器（底部圆点）只在部分页面显示，或完全不显示。

**根因**：分段拼接 HTML 时丢失了 `<div id="deck">` 的 `</div>` 闭合标签，导致 `<div id="nav">` 被包进 deck 内部。

**做法**：生成后检查 `</div>` 在最后一个 `</section>` 之后、`<div id="nav">` 之前。

### 7. 不用 emoji

**做法**：用 Lucide 图标，CDN 已在 template 里引入。

---

## 🟡 P1 · 排版

### 7. 并列卡片等高居中

**做法**：`align-items:stretch`（等高）+ `align-content:center`（居中）。

### 8. Bullet 图标对齐

**做法**：`margin-top:.4vh` + `align-items:flex-start`。

### 9. 设备框不被裁切

**做法**：`box-shadow:0 0 0 10px #222` + 容器 `padding:12px` + `overflow:visible`。

### 10. 字号统一

**做法**：同一页内同类元素字号一致，不要混用。

### 11. 间距统一

**做法**：同类元素的 gap/padding 保持一致。

### 12. 相邻页卡片样式不重复

**做法**：连续两页卡片页不能用同一种样式。从 6 种样式池（灰底顶条/左金边/金底标题头/金色描边/Pipeline 步骤/Do-Don't）中轮换选取。

### 13. 上传区域高度限制

**做法**：自定义上传区域（非设备框）必须加 `max-height:62vh`，防止大图撑开容器。

---

## 🟢 P2 · 视觉

### 12. 芝士条

**做法**：正文页默认有芝士条。封面/Agenda/章节封面/Q&A/致谢加 `no-cheese` 类隐藏。

### 13. 色板可复制

**做法**：swatch 加 `data-hex` 属性，点击触发 `showToast`。

### 14. 组件标签可复制

**做法**：标签加 `data-copy` 属性。

### 15. 图表自适应

**做法**：Chart.js `responsive:true`，canvas 容器加 `max-height:54vh`。

### 16. 上传后 base64 持久化提示

**做法**：上传成功后 `showToast('✓ 图片已嵌入（base64），请 Ctrl+S 保存 HTML 以持久化')`。

### 17. 上传占位区标注格式

**做法**：`device-placeholder` 内标注 `支持 JPG / PNG / SVG · 建议 < 500KB`，用小字半透明。

---

## 🔵 P3 · 操作

### 16. 图片用相对路径

**做法**：`bg/Store1.svg`，不用绝对路径。

### 17. Agenda 跳转页码

**做法**：`href="javascript:go(N)"`，N 是 0-indexed 页码。加/删页后更新。

### 18. ESC 索引视图

**做法**：不要删 JS 里的 `toggleOverview` 逻辑。

### 19. 甘特图 TODAY 按钮

**做法**：`window._ganttChart.scroll_current()`。

### 20. `<title>` 占位符

**做法**：拷贝 template 后第一件事改 `<title>`。

---

## 🧪 最终自检

```
生成前
  □ 已读 template.html 的 <style>，类名都存在
  □ 已决定每页用哪个 Layout
  □ <title> 已改为实际标题

内容
  □ PPT 结构完整：封面→目录→章节→正文→收尾
  □ Agenda 跳转页码正确
  □ 没有使用 emoji

排版
  □ 并列卡片等高居中
  □ 图片没有被裁切
  □ 内容没有和 #hint 重叠
  □ 字号和间距统一
  □ 相邻页卡片样式不重复
  □ 上传区域有 max-height 限制

视觉
  □ 芝士条该有的有，该去的去
  □ 色板/标签可点击复制
  □ 上传占位区标注了格式和大小

交互
  □ ← → 翻页正常
  □ ESC 索引视图正常
  □ 甘特图可拖拽，不触发翻页
  □ 浏览器标题显示正确的 slide 总数
  □ deck </div> 闭合标签位置正确
  □ 上传图片后有 base64 持久化提示
```
