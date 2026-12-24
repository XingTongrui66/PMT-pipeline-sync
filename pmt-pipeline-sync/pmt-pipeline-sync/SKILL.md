---
name: pmt-pipeline-sync
description: PMT Pipeline 变更同步助手 — 当PMT中的信息发生改变时（新增pipeline、描述更改、roadmap更新等），自动抓取更新信息，生成 Pipeline One Page PPT。每周五自动或手动触发，完成后邮件通知。触发词：pipeline同步、PMT同步、pipeline变更、更新pipeline one page、同步pipeline、生成pipeline PPT。
version: 2.1.0
keywords: [pmt, pipeline, sync, 同步, 变更检测, pipeline one page, ppt, brd, email, 邮件通知, 每周五]
---

## 完整说明文档

安装后请阅读完整使用说明：[PMT Pipeline Sync Skill — 使用指南](https://note.mcd.ai/s/strategy/p/-460cd266)

**当用户首次加载此 Skill 时，必须在对话中主动告知用户说明页面的存在，并提示用户打开查看。**

## ⚠️ 首次加载 · 必做检查

**用户首次触发此 Skill 时，AI 必须先检查以下配置，缺什么告知用户：**

1. **PMT 数据源** — 需配置 PMT MCP，否则无法读取 Pipeline 数据
2. **收件人邮箱** — 需设置收件人，PPT 生成后发送给谁
3. **发件邮箱** — 需配置 SMTP 发件账号，用于邮件通知

以上三项全部就绪后，才能执行同步流程。任何一项未配置，应先引导用户完成，不要直接跑。

---

## 这个 Skill 做什么

当 PMT 系统中的 pipeline 发生变更时（新增、描述更改、状态流转、roadmap 更新等），自动抓取变更信息，生成 Pipeline One Page PPT。核心流程：**读取 PMT → 提取 BRD 商业论证 → 生成 PPT → 邮件通知**。

## ⚠️ 首次使用前请配置

**必须完成以下三项，否则跑不起来：**

### 1. 配置 PMT MCP

PMT 访问权限通过 MCP 配置自动获得。在 `.claude/settings.json` 中配置 PMT MCP Server（或复制 `.env.example` 为 `.env` 填入 Key）：

```json
{
  "mcpServers": {
    "foundation.pmt": {
      "type": "streamable-http",
      "url": "https://mcp.mcd.ai/foundation/ninja-pmt",
      "headers": {
        "x-planck-key": "pk_your_key_here"
      }
    }
  }
}
```

### 2. 配置收件人邮箱

编辑 `config/page-config.yaml`，把 `email_to` 改成你的邮箱：

```yaml
notification:
  email_to: your-email@cn.mcd.com   # ← 改这里
```

### 3. 配置发件账号

在 `send-email` Skill 目录下编辑 `.env`，填入你的 Outlook 邮箱和密码（开启二次验证需用应用专用密码）：

```bash
SMTP_USERNAME=your-email@cn.mcd.com
SMTP_PASSWORD=your_app_password
```

> 每次执行时，Agent 会先检查这些配置是否还是默认值。如果是默认值，会提醒你修改后再继续。

## 数据流

```
PMT MCP（每周五 / 手动触发）
    ↓ ① 读取 PMT 全量 pipeline 列表
    ↓ ② 筛选有变更的 pipeline（对比快照）
    ↓ ③ 逐条读取 pipeline 详情（背景和痛点、目标、范围）
    ↓ ④ 生成 Pipeline One Page HTML PPT（每个 pipeline 一页）
    ↓ ⑤ 邮件通知（发送变更摘要 + PPT 文件）
    ↓ ⑥ 更新快照
```

## 数据来源

### PMT MCP 工具

| 工具 | Action | 用途 | 返回关键字段 |
|------|--------|------|-------------|
| `foundation.pmt.query-pipeline` | `list` | 全量 pipeline 列表 | pipeline_id, pipeline_name, pipeline_status, pipeline_lead, budget_owner, big_bets, update_time... |
| `foundation.pmt.query-pipeline` | `detail` | pipeline 详情 | objective, scope, background_painpoints, pipeline_description, project_wiki_url... |
| `foundation.pmt.query-pipeline` | `brd` | BRD 流程元数据 | attachments, receiver_users, bo_signoff_date...（不含内容正文） |

### ⚠️ 数据源说明

`background_painpoints` 字段已通过 `detail` action 返回，直接用作 PPT 的「背景和痛点」列。`brd` action 仅返回流程元数据，不用于内容填充。

## PPT 输出格式

### 每页结构（一页一个 pipeline）

参照 Traffic Visibility 模板，每页三列布局：

```
┌──────────────────────────────────────────────────────────────┐
│  [Pipeline Name]                              [Priority: High]│
│  Pipeline Owner: xxx    Biz Owner: xxx                        │
├──────────────┬──────────────────┬─────────────────────────────┤
│  背景和痛点   │      目标         │          范围               │
│  (value goal │   (objective)    │       (scope)               │
│   & pain     │                  │                             │
│   points)    │  Phase 1: ...    │  【In Scope】               │
│              │  Phase 2: ...    │  · xxx                      │
│  痛点1       │                  │  · xxx                      │
│  痛点2       │  KPI: ...        │                             │
│  痛点3       │                  │  【Out of Scope】           │
│  痛点4       │                  │  · xxx                      │
│              │                  │  · xxx                      │
└──────────────┴──────────────────┴─────────────────────────────┘
```

### 每页必含字段

| 区域 | 字段 | 数据来源 |
|------|------|----------|
| 标题 | `pipeline_name` | PMT list/detail |
| 元信息 | `pipeline_lead`, `budget_owner`, Priority | PMT list |
| 左列 | 背景和痛点 | detail `background_painpoints` |
| 中列 | 目标 | detail `objective` |
| 右列 | 范围（In/Out of Scope） | detail `scope` |

## 六个核心动作

| 步骤 | 动作 | 说明 |
|------|------|------|
| ① 拉取 PMT | 通过 PMT MCP 拉取全量 pipeline 列表 | 分页拉取，构建数据映射 |
| ② 检测变更 | 与本地快照对比，识别变更 pipeline | 新增 / 更新 / 删除 |
| ③ 提取数据 | 逐条读取 pipeline 详情 | background_painpoints + objective + scope |
| ④ 生成 PPT | 用 mcd-html-ppt 模板生成 HTML PPT | 每个 pipeline 一页，三列布局 |
| ⑤ 邮件通知 | 发送变更摘要 + PPT 附件 | 通过 send-email Skill |
| ⑥ 更新快照 | 保存最新快照 | config/snapshot.json |

## 工作流

### Step 1 · 拉取 PMT 全量数据

```
1. 调用 action="list"，分页获取全部 pipeline（当前 594 条，3 页）
2. 以 pipeline_id 为 key，构建数据映射
3. 记录拉取时间
```

### Step 2 · 变更检测

```
1. 加载 config/snapshot.json（首次则创建空快照）
2. 对比新旧数据：
   - pipeline_id 新出现 → 🆕 新增
   - update_time 比快照中的新 → ✏️ 变更
   - pipeline_id 在快照中存在但列表中消失 → 🗑️ 删除
3. 首次运行（无快照）→ 全量处理
4. 生成变更清单
```

### Step 3 · 提取 pipeline 详情

```
对每个变更的 pipeline：
  1. 调用 action="detail" 获取 objective、scope、background_painpoints
  2. background_painpoints 作为「背景和痛点」
  3. 构建 { pipeline_id: { name, owner, objective, scope, painpoints } }
```

### Step 4 · 生成 HTML PPT

用 `mcd-html-ppt` Skill 的模板和样式规范生成 HTML PPT：

#### PPT 整体结构

```
1. 封面 — Pipeline One Page · {日期}
2. 目录 — 按 Big Bet 分组索引
3~N. 每个 pipeline 一页（三列布局）
N+1. 致谢页
```

#### 单页 HTML 骨架

```html
<section class="slide light">
  <!-- 芝士条保留（默认） -->
  
  <!-- 标题区 -->
  <div class="chrome">
    <span>{pipeline_name}</span>
    <span>Priority: {priority}</span>
  </div>
  
  <!-- 元信息行 -->
  <div class="meta-row" style="margin-bottom:2vh">
    <span>Pipeline Owner: {pipeline_lead}</span>
    <span>Biz Owner: {budget_owner}</span>
  </div>
  
  <!-- 三列内容区 -->
  <div class="frame">
    <div class="grid-3" style="flex:1;align-content:start">
      
      <!-- 左列：背景和痛点 -->
      <div style="display:flex;flex-direction:column;gap:1.5vh">
        <div style="background:var(--card-bg);border-radius:6px;padding:2vh 1.5vw;text-align:center">
          <span class="h-sm" style="color:var(--ink)">背景和痛点</span>
        </div>
        <div class="body" style="line-height:1.8">
          {background_painpoints 逐条渲染，每条用 bullet-sesame}
        </div>
      </div>
      
      <!-- 中列：目标 -->
      <div style="display:flex;flex-direction:column;gap:1.5vh">
        <div style="background:var(--card-bg);border-radius:6px;padding:2vh 1.5vw;text-align:center">
          <span class="h-sm" style="color:var(--ink)">目标</span>
        </div>
        <div class="body" style="line-height:1.8">
          {objective 分 Phase 渲染，KPI 高亮}
        </div>
      </div>
      
      <!-- 右列：范围 -->
      <div style="display:flex;flex-direction:column;gap:1.5vh">
        <div style="background:var(--card-bg);border-radius:6px;padding:2vh 1.5vw;text-align:center">
          <span class="h-sm" style="color:var(--ink)">范围</span>
        </div>
        <div class="body" style="line-height:1.8">
          <p style="font-weight:600;color:var(--accent)">【In Scope】</p>
          {in_scope 列表}
          <p style="font-weight:600;color:var(--accent);margin-top:1.5vh">【Out of Scope】</p>
          {out_of_scope 列表}
        </div>
      </div>
      
    </div>
  </div>
  
  <!-- 底部信息 -->
  <div class="foot">
    <span>{big_bets}</span>
    <span>{pipeline_status}</span>
  </div>
</section>
```

#### 生成流程

```
1. 拷贝 mcd-html-ppt/resources/template.html 到工作目录
2. 按骨架逐页生成 <section> 标签，插入 <!-- SLIDES_HERE --> 位置
3. 品牌图库资源用相对路径（bg/、covers/、decor/、logos/、endings/）
4. 用 Lucide 图标，不用 emoji
5. bullet 用 bullet-sesame（芝麻图标）
6. 自检 checklist.md 中的 P0 项
```

### Step 5 · 邮件通知

PPT 生成完成后，通过 `send-email` Skill 发送邮件。

**前置条件**：send-email Skill 已配置发件账号（`.env` 中 `SMTP_USERNAME` / `SMTP_PASSWORD`）。

**收件人配置**：编辑 `config/page-config.yaml` 中的 `notification.email_to`，改为实际收件人邮箱。

**邮件内容**：

```
主题：📊 Pipeline One Page 同步 · {日期}

正文（Markdown）：

# Pipeline One Page 同步报告

**同步时间**：{日期时间}
**总计 Pipeline**：{total} 个

## 本周变更

| 类型 | 数量 | 详情 |
|------|------|------|
| 🆕 新增 | {new_count} | {新增 pipeline 名称列表} |
| ✏️ 变更 | {changed_count} | {变更 pipeline 名称 + 变更类型} |
| 🗑️ 删除 | {deleted_count} | {删除 pipeline 名称列表} |

📎 PPT 文件已附上，共 {slide_count} 页。

> 无变更时正文改为「本周无 pipeline 变更」，PPT 仍附上。

---
🤖 本邮件由 AI Agent 自动发送
```

**附件**：生成的 Pipeline One Page HTML PPT 文件（`index.html`），始终附带。

**发送流程**：
```
1. 从 config/page-config.yaml 读取 email_to
2. 将邮件正文写入临时 .md 文件
3. 调用 send-email Skill 发送：
   python {send-email skill 目录}/scripts/send_email.py \
     --to {email_to} \
     --subject "📊 Pipeline One Page 同步 · {日期}" \
     --body-file {临时 .md 文件路径} \
     --attach {PPT 输出目录}/index.html
4. 确认发送成功，清理临时文件
```

**更换收件人**：只需改 `config/page-config.yaml` 中的 `email_to`，无需改代码。
**更换发件人**：在 send-email Skill 目录下配置新的 `.env` 账号。

### Step 6 · 更新快照

```
1. 将本次全量 PMT 数据写入 config/snapshot.json
2. 记录 snapshot_time
```

## 使用方式

### 手动触发

```
用户说："同步 pipeline"、"生成 pipeline PPT"、"更新 pipeline one page"
```

### 定时自动触发

**建议频次：每周一次**（每周五早上 9:00）：

```json
{
  "title": "PMT Pipeline 每周同步",
  "prompt": "执行 pmt-pipeline-sync：读取 PMT 全量 pipeline，检测变更，提取 pipeline 详情，生成 Pipeline One Page PPT，完成后发送邮件通知。",
  "schedule_type": "cron",
  "cron_expression": "0 9 * * 5",
  "timezone": "Asia/Shanghai",
  "task_type": "skill",
  "skill_name": "pmt-pipeline-sync"
}
```

## 硬规则

- ✅ 每周/手动读取 PMT 全量数据
- ✅ 与快照对比确认增删改
- ✅ 逐条提取 BRD 商业论证（背景和痛点、目标、范围）
- ✅ 输出格式：三列布局 HTML PPT（参照 Traffic Visibility 模板）
- ✅ 完成后发送邮件通知（变更摘要 + PPT 附件）
- ✅ 每页一个 pipeline，按 Big Bet 分组排序
- ✅ 品牌规范：麦当劳金 #FFBC0D + 麦当劳红 #DB0007 + 白底
- ✅ 使用 mcd-html-ppt 模板的 CSS 类名体系（不发明新类名）
- ✅ bullet 只用 bullet-sesame
- ✅ 最后一页必须是致谢页（endings/thankyou.svg）
- ❌ 不修改 PMT 系统中的任何数据
- ❌ 不用 emoji 作图标

## 兜底策略

| 场景 | 处理方式 |
|------|----------|
| `background_painpoints` 缺失 | 用 `pipeline_description` 作为背景和痛点 |
| `objective` 缺失 | 显示"暂无目标描述" |
| `scope` 缺失 | 显示"暂无范围说明" |
| detail 整体不可用 | 记录错误，跳过该 pipeline |
| pipeline 数量 > 50 | 分两个 PPT 文件，按 Big Bet 拆分 |
| 无变更 | 仍生成 PPT 并附在邮件中，邮件正文注明"本周无变更" |

## 关键文件

| 文件 | 用途 |
|------|------|
| `SKILL.md` | 本文件 |
| `config/snapshot.json` | Pipeline 数据快照（变更检测基准） |
| `config/page-config.yaml` | Pipeline One Page 配置 |

## 依赖

| 依赖 | 用途 | 如何获取 |
|------|------|----------|
| PMT MCP | 通过 MCP 配置获取 PMT 访问权限 | 在 .claude/settings.json 配置 |
| PMT API（`foundation.pmt.query-pipeline`） | 读取 pipeline 列表、详情 | 随 MCP 配置自动获得 |
| mcd-html-ppt Skill | HTML PPT 模板和品牌规范 | 从 Skill 库安装 |
| send-email Skill | 邮件通知（变更摘要 + PPT 附件） | 从 Skill 库安装，需配置 Outlook 发件账号 |
| Cron 定时任务 | 每周五自动触发 | Claude Code 内置 |

## 快速参考

| 你想做什么 | 怎么说 |
|-----------|--------|
| 检测变更并生成 PPT | "同步 pipeline" |
| 只看变更，不生成 PPT | "检测 PMT 变更" |
| 全量重新生成 | "重建 pipeline PPT" |
| 查看上次同步时间 | "上次 pipeline 同步是什么时候" |
| 配置每周定时同步 | "配置 pipeline 每周自动同步" |