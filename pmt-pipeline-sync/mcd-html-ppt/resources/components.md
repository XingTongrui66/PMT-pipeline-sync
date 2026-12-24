# 组件手册 · Components

## Text Box 样式（9 种）

3 种圆角 × 3 种填充，标签名可点击复制。

| 标签名 | 圆角 | 填充 | HTML |
|---|---|---|---|
| `rect-gray` | 直角 | 灰底 | `<span class="tbox tbox-gray" style="border-radius:0">Text</span>` |
| `rect-goldBorder` | 直角 | 金边 | `<span class="tbox tbox-gold-border" style="border-radius:0">Text</span>` |
| `rect-goldBg` | 直角 | 金底 | `<span class="tbox tbox-gold-bg" style="border-radius:0">Text</span>` |
| `round-gray` | 6px | 灰底 | `<span class="tbox tbox-gray" style="border-radius:6px">Text</span>` |
| `round-goldBorder` | 6px | 金边 | `<span class="tbox tbox-gold-border" style="border-radius:6px">Text</span>` |
| `round-goldBg` | 6px | 金底 | `<span class="tbox tbox-gold-bg" style="border-radius:6px">Text</span>` |
| `diag-gray` | 对角 | 灰底 | `<span class="tbox tbox-gray" style="border-radius:8px 0 8px 0">Text</span>` |
| `diag-goldBorder` | 对角 | 金边 | `<span class="tbox tbox-gold-border" style="border-radius:8px 0 8px 0">Text</span>` |
| `diag-goldBg` | 对角 | 金底 | `<span class="tbox tbox-gold-bg" style="border-radius:8px 0 8px 0">Text</span>` |

---

## Bullet Points（3 种图标）

**关键约束：** `margin-top:.4vh` 让图标和文字首行对齐。

```html
<div style="display:flex;align-items:flex-start;gap:.5vw">
  <img src="decor/bullets/bullet-sesame.svg" style="width:.9vw;height:.9vw;flex-shrink:0;margin-top:.4vh">
  <span style="font-size:max(13px,1.1vw)">文字内容</span>
</div>
```

| 标签名 | 图标 | 颜色 | 推荐场景 |
|---|---|---|---|
| `bullet-sesame` | 芝麻 | 金色 | 默认推荐，通用 |
| `bullet-arrow` | 箭头 | 红色 | 强调/行动项 |
| `bullet-chips` | 薯条 | 金色 | 装饰性列表 |

---

## Cards（8 种）

### 小卡片（4 种）

| 标签名 | 样式 | HTML 骨架 |
|---|---|---|
| `card-goldHeader` | 金底标题头 + 白底内容 | `<div style="border-radius:8px;overflow:hidden;border:1.5px solid var(--brand)"><div style="background:var(--brand);padding:1vh 1vw"><div style="font-weight:700;color:var(--ink)">Title</div></div><div style="padding:1.2vh 1vw;opacity:.75">Content</div></div>` |
| `card-leftBorder` | 左金边 + 灰底 | `<div style="border-radius:8px;border-left:4px solid var(--brand);background:var(--card-bg);padding:1.5vh 1.2vw">...</div>` |
| `card-outline` | 金色描边 | `<div style="border:1.5px solid var(--brand);border-radius:8px;padding:1.5vh 1.2vw">...</div>` |
| `card-goldFill` | 全金底 | `<div style="border-radius:8px;background:var(--brand);padding:1.5vh 1.2vw;color:var(--ink)">...</div>` |

### 大卡片（4 种）

| 标签名 | 样式 |
|---|---|
| `card-iconCircle` | 圆形金底图标 + 标题 + 描述 |
| `card-iconSquare` | 方形黑底图标 + 标题 + 描述 |
| `card-tags` | 标签组 + 标题 + 描述 |
| `card-stat` | 大数字 + 标题 + 描述 |

### 悬浮标签卡片（2 种）

从 IT-PPT Template 2026 第 45 页提取，适合 3×2 网格布局。

#### card-floatTag · 圆角矩形 + 悬浮金色标签

灰边圆角卡片，标题标签悬浮在左上角外侧，金底对角圆角，黑色文字。

```html
<div style="position:relative;border-radius:12px;border:1.5px solid #D9D9D9;background:#fff;padding:28px 20px 24px;min-height:14vh">
  <!-- 悬浮标题标签：金底对角圆角，左上角超出卡片 -->
  <div style="position:absolute;top:-14px;left:18px;background:var(--brand);border-radius:8px 0 8px 0;padding:3px 12px;font-size:max(12px,.9vw);font-weight:700;color:var(--ink);white-space:nowrap">
    标题
  </div>
  <!-- 正文 -->
  <p class="body">内容文字</p>
</div>
```

**使用约束：**
- 外层容器需要 `margin-top:14px` 给标签留出悬浮空间
- 标签文字不超过 8 个字，否则超出卡片宽度
- 适合 `grid-3` / `grid-6` 布局，不适合单列

---

#### card-floatIcon · 对角圆角 + 金边 + 悬浮圆形图标

金边对角圆角卡片（左上右下圆），金底圆形图标悬浮在顶部居中。

```html
<div style="position:relative;border-radius:0 16px 0 16px;border:1.5px solid var(--brand);background:#fff;padding:45px 18px 22px;min-height:14vh;margin-top:30px">
  <!-- 悬浮圆形图标：金底，顶部居中超出卡片 -->
  <div style="position:absolute;top:-30px;left:50%;transform:translateX(-50%);width:60px;height:60px;border-radius:50%;background:var(--brand);display:flex;align-items:center;justify-content:center;box-shadow:0 2px 8px rgba(255,188,13,.4)">
    <i data-lucide="zap" style="width:20px;height:20px;color:var(--ink)"></i>
  </div>
  <!-- 标题 -->
  <div style="text-align:center;font-size:max(14px,1.1vw);font-weight:700;color:var(--ink);margin-bottom:14px">
    标题
  </div>
  <!-- 正文 -->
  <p class="body">内容文字</p>
</div>
```

**使用约束：**
- 外层容器需要 `margin-top:30px` 给图标留出悬浮空间
- 图标圆圈固定 60×60px，图标本身固定 20×20px（不随卡片缩放）
- `border-radius:0 16px 0 16px` = 右上、左下圆角，左上、右下直角
- 适合 `grid-3` / `grid-6` 布局，同一页内建议统一使用同一种悬浮卡片

---

### 卡片轮换策略

#### 第一步：按内容选类型

| 内容特征 | 推荐类型 |
|---------|---------|
| 纯文字、信息密度高、需快速扫读 | 小卡片 |
| 有图标、功能介绍、特性说明 | 大卡片 |
| 有图标、视觉层次感要求高 | 悬浮卡片 |
| 有大数字、数据展示 | 大卡片 · card-stat |

#### 第二步：跨类型交替轮换（推荐顺序）

相邻卡片页按"小 → 大 → 悬浮 → 小 → 大 → 悬浮"循环，**布局类型本身就在变**，视觉差异最大：

```
第 N 页   小卡片   · card-goldHeader   (A1)
第 N+x 页 大卡片   · card-iconCircle   (B1)
第 N+y 页 悬浮卡片 · card-floatTag     (C1)
第 N+z 页 小卡片   · card-leftBorder   (A2)
第 N+w 页 大卡片   · card-iconSquare   (B2)
第 N+v 页 悬浮卡片 · card-floatIcon    (C2)
```

#### 第三步：同类型内的样式轮换池

| 类型 | 轮换池（按顺序） |
|------|----------------|
| 小卡片 | goldHeader → leftBorder → outline → goldFill |
| 大卡片 | iconCircle → iconSquare → tags → stat |
| 悬浮卡片 | floatTag → floatIcon |

**硬规则：相邻两页不能用同一个具体样式名。**

---

## 编号圆圈

```html
<div class="num-circle num-gold">1</div>  <!-- 金底黑字 -->
<div class="num-circle num-black">2</div> <!-- 黑底白字 -->
<div class="num-circle num-red">3</div>   <!-- 红底白字 -->
```

---

## 分隔线

```html
<div class="line-gold" style="width:60%"></div>   <!-- 金色 -->
<div class="line-black" style="width:60%"></div>  <!-- 黑色 -->
<div class="line-red" style="width:60%"></div>    <!-- 红色 -->
```

---

## 设备框

### PC（1440×900）

```html
<div style="border:10px solid #222;border-radius:30px;overflow:hidden">
  <img src="ui-placeholder/pc.svg" style="width:100%;display:block">
</div>
```

### Mobile（375×812）

```html
<div style="border:10px solid #222;border-radius:30px;overflow:hidden">
  <img src="ui-placeholder/mobile.svg" style="width:100%;display:block">
</div>
```

**关键约束：**
- 用 `box-shadow:0 0 0 10px #222` 或 `border:10px solid #222`
- `border-radius:30px`
- 图片 `max-width:calc(100% - 24px)` 留描边空间
- 设备展示页的 slide 需要 `overflow:visible`

---

## Chart.js 图表

template.html 已内置 Chart.js CDN 和麦当劳主题色配置。

### 主题色数组

```javascript
const MCD_COLORS = ['#FFBC0D','#DA0003','#C2935C','#95BB46','#68639F','#8E95A1'];
```

### 支持的图表类型

| 类型 | Chart.js type | 用途 |
|---|---|---|
| 柱状图 | `bar` | 对比数据 |
| 折线图 | `line` | 趋势变化 |
| 环形图 | `doughnut` | 占比分布 |
| 饼图 | `pie` | 占比分布 |
| 雷达图 | `radar` | 多维评估 |
| 水平柱状图 | `bar` (indexAxis:'y') | 排名对比 |

### 使用方式

```html
<canvas id="my-chart"></canvas>
<script>
new Chart(document.getElementById('my-chart'), {
  type: 'bar',
  data: { labels: [...], datasets: [{ data: [...], backgroundColor: MCD_COLORS }] },
  options: { responsive: true, maintainAspectRatio: false }
});
</script>
```

---

## 纯 HTML 甘特图

> 替代 Frappe Gantt，纯 HTML/CSS table 实现。文字始终可见，不依赖第三方库。

### 任务数据格式

```javascript
var tasks = [
  { name:'任务名', start:'2026-01', end:'2026-03', progress:100, color:'#FFBC0D', textColor:'#222', dates:'01/05 → 03/27' },
  { name:'任务名', start:'2026-04', end:'2026-08', progress:20,  color:'#95BB46', textColor:'#222', dates:'04/20 → 08/14' },
];
```

| 字段 | 说明 |
|---|---|
| `name` | 任务名称 |
| `start` | 起始月份 `YYYY-MM` |
| `end` | 结束月份 `YYYY-MM` |
| `progress` | 进度百分比 0-100 |
| `color` | 进度条颜色（HEX） |
| `textColor` | 条内文字颜色（深色条用 `#fff`，浅色条用 `#222`） |
| `dates` | 显示在条内的日期文字 |

### 推荐配色

| 颜色 | HEX | textColor | 适用 |
|---|---|---|---|
| 麦当劳金 | `#FFBC0D` | `#222` | 已完成/里程碑 |
| 麦当劳红 | `#DA0003` | `#fff` | 关键路径 |
| 生菜绿 | `#95BB46` | `#222` | 开发中 |
| 紫色 | `#68639F` | `#fff` | 后端/运维 |
| 纸袋褐 | `#C2935C` | `#fff` | 算法/特殊任务 |
| 托盘灰 | `#8E95A1` | `#222` | 待开始 |
| 正文黑 | `#222222` | `#fff` | 测试 |

### 完整渲染脚本

```javascript
(function(){
  var tasks = [
    // ← 替换为你的任务数据
  ];

  // 构建月份数组（修改起止月份适配你的项目）
  var startYear = 2026, startMonth = 1;
  var endYear = 2027, endMonth = 6;
  var months = [];
  var yearGroups = [];
  for(var y=startYear;y<=endYear;y++){
    var count=0;
    for(var m=(y===startYear?startMonth:1);m<=12;m++){
      var key=y+'-'+(m<10?'0'+m:m);
      months.push({key:key, label:m+'月', year:y});
      count++;
      if(y===endYear && m===endMonth) break;
    }
    yearGroups.push({year:y, count:count});
  }

  // 渲染表头 — 年份行
  var yearRow = document.getElementById('gantt-year-row');
  yearGroups.forEach(function(g){
    var th = document.createElement('th');
    th.colSpan = g.count;
    th.className = 'gantt-year';
    th.textContent = g.year;
    yearRow.appendChild(th);
  });

  // 渲染表头 — 月份行（todayKey 改为当前月份）
  var monthRow = document.getElementById('gantt-month-row');
  var todayKey = new Date().getFullYear()+'-'+(new Date().getMonth()+1<10?'0':'')+(new Date().getMonth()+1);
  months.forEach(function(m){
    var th = document.createElement('th');
    th.className = 'gantt-month' + (m.key===todayKey?' gantt-month-today':'');
    th.textContent = m.label;
    th.dataset.col = m.key;
    monthRow.appendChild(th);
  });

  // 渲染任务行
  var tbody = document.getElementById('gantt-body');
  tasks.forEach(function(t){
    var tr = document.createElement('tr');
    tr.className = 'gantt-row';
    var tdName = document.createElement('td');
    tdName.className = 'gantt-task-name';
    tdName.textContent = t.name;
    tr.appendChild(tdName);
    var startIdx=-1, endIdx=-1;
    months.forEach(function(m,i){ if(m.key===t.start) startIdx=i; if(m.key===t.end) endIdx=i; });
    if(startIdx<0) startIdx=0;
    if(endIdx<0) endIdx=months.length-1;
    var span = endIdx - startIdx + 1;
    for(var i=0;i<months.length;i++){
      var td = document.createElement('td');
      td.className = 'gantt-cell' + (months[i].key===todayKey?' gantt-cell-today':'');
      if(i===startIdx){
        td.colSpan = span;
        td.style.padding = '0 2px';
        var bar = document.createElement('div');
        bar.className = 'gantt-bar';
        bar.style.background = t.color;
        if(t.progress>0 && t.progress<100){
          var prog = document.createElement('div');
          prog.className = 'gantt-bar-progress';
          prog.style.width = t.progress+'%';
          bar.appendChild(prog);
        }
        var nameSpan = document.createElement('span');
        nameSpan.className = 'gantt-bar-name';
        nameSpan.style.color = t.textColor;
        nameSpan.textContent = t.name;
        bar.appendChild(nameSpan);
        var dateSpan = document.createElement('span');
        dateSpan.className = 'gantt-bar-date';
        dateSpan.style.color = t.textColor;
        dateSpan.textContent = t.dates;
        bar.appendChild(dateSpan);
        if(t.progress>0){
          var pctSpan = document.createElement('span');
          pctSpan.className = 'gantt-bar-pct';
          pctSpan.style.color = t.textColor;
          pctSpan.textContent = t.progress+'%';
          bar.appendChild(pctSpan);
        }
        td.appendChild(bar);
        tr.appendChild(td);
        i += span - 1;
      } else {
        tr.appendChild(td);
      }
    }
    tbody.appendChild(tr);
  });

  // 定位"今日"竖线（用列索引+日期比例计算，不依赖 getBoundingClientRect）
  function positionTodayLine(){
    var container = document.getElementById('gantt-container');
    var line = document.getElementById('gantt-today-line');
    var todayTh = document.querySelector('.gantt-month-today');
    if(!todayTh || !container || !line) return;
    var allMonthTh = document.querySelectorAll('#gantt-month-row th');
    var todayIdx = -1;
    allMonthTh.forEach(function(th,i){ if(th.classList.contains('gantt-month-today')) todayIdx = i; });
    if(todayIdx < 0) return;
    var cornerTh = document.querySelector('.gantt-corner');
    var cornerW = cornerTh ? cornerTh.offsetWidth : 120;
    var table = document.getElementById('gantt-table');
    var totalMonths = allMonthTh.length;
    var colW = (table.offsetWidth - cornerW) / totalMonths;
    // 按当天在当月的比例精确定位（如 5月6日 → 6/31 ≈ 0.19）
    var now = new Date();
    var dayOfMonth = now.getDate();
    var daysInMonth = new Date(now.getFullYear(), now.getMonth()+1, 0).getDate();
    var dayRatio = dayOfMonth / daysInMonth;
    var left = cornerW + todayIdx * colW + colW * dayRatio;
    line.style.left = left + 'px';
  }
  setTimeout(positionTodayLine, 200);
  // 暴露给翻页钩子，翻到甘特图页时重新定位
  window._ganttPositionLine = positionTodayLine;

  // 阻止容器内滚轮冒泡到翻页
  var gc = document.getElementById('gantt-container');
  gc.addEventListener('wheel', function(e){ e.stopPropagation(); }, { passive:false });
  gc.addEventListener('touchstart', function(e){ e.stopPropagation(); }, { passive:true });
  gc.addEventListener('touchend', function(e){ e.stopPropagation(); }, { passive:true });
  gc.addEventListener('touchmove', function(e){ e.stopPropagation(); }, { passive:true });
})();
```

### 关键约束

- 容器 `overflow:auto` 允许双向滚动
- 表头 `position:sticky;top:0` 固定在顶部
- 任务名列 `position:sticky;left:0` 固定在左侧
- `table height:100%` 让行高自动撑满容器
- 进度条内文字颜色需根据 bar 底色手动指定 `textColor`
- 容器内 `stopPropagation` 防止手势冲突翻页

---

## Toast 提示

```javascript
showToast('✓ 已复制 #FFBC0D');
```

---

## 点击复制

给任何元素加 `data-copy` 属性即可点击复制文字内容：
```html
<span data-copy>round-goldBorder</span>
```

给色板卡片加 `data-hex` 属性即可点击复制色号：
```html
<div class="swatch" data-hex="#FFBC0D">...</div>
```

---

## Lucide 图标

template.html 已引入 Lucide CDN。用法：

```html
<i data-lucide="icon-name" style="width:2vw;height:2vw;stroke:currentColor;stroke-width:1.8"></i>
```

### 常用图标

| 场景 | 图标名 |
|---|---|
| 时间 | clock, calendar, timer |
| 品质 | shield-check, award, badge-check |
| 服务 | smile, heart, thumbs-up |
| 搜索 | search, eye, scan |
| 设计 | palette, brush, layers |
| 代码 | code, terminal, git-branch |
| 发布 | rocket, send, upload |
| 数据 | bar-chart-3, trending-up, activity |
| 位置 | map-pin, navigation, globe |
| 自然 | leaf, sun, cloud |
