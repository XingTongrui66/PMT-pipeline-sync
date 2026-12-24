# pmt-pipeline-sync

PMT Pipeline 变更同步助手 — 当 PMT 中的信息发生改变时（新增 pipeline、描述更改、roadmap 更新等），自动抓取更新信息，生成 Pipeline One Page PPT。每周五自动或手动触发，完成后邮件通知。

> ⚠️ **首次使用前请配置收件人邮箱和发件账号**，详见下方「配置邮件通知」章节。

## 功能

- 从 PMT MCP 读取 27 Strategic pipeline 全量数据
- 提取每个 pipeline 的 background_painpoints（背景和痛点）、objective（目标）、scope（范围）
- 按 Value Chain（2C → 2S → 2E → IT Foundation）分组
- 生成横向翻页 HTML PPT，每页三列布局（背景和痛点 / 目标 / 范围）
- 完成后自动发送邮件通知（变更摘要 + PPT 附件）
- 支持定时自动触发（每周五）或手动触发

## 目录结构

```
pmt-pipeline-sync/
├── README.md                          ← 本文件
├── SKILL.md                           ← Claude Code Skill 定义
├── .env.example                       ← 环境变量模板
├── config/
│   ├── page-config.yaml               ← 页面配置（同步策略、展示格式）
│   ├── snapshot.json                  ← Pipeline 数据快照（变更检测基准）
│   └── pipeline_ids.json              ← 需同步的 pipeline ID 列表
├── scripts/
│   ├── fetch_details.py               ← 从 PMT MCP 拉取 pipeline 详情
│   ├── gen_slides.py                  ← 生成 slides HTML 内容
│   └── build.py                       ← 一键生成 PPT（fetch + gen + splice）
└── resources/
├── resources/
│   ├── template.html                  ← PPT HTML 模板（麦当劳品牌规范）
│   ├── decor/
│   │   ├── bullet-sesame.svg          ← 品牌 bullet 图标
│   │   └── cheese.svg                 ← 芝士条装饰
│   └── endings/
│       └── thankyou.svg               ← 致谢页图标
```

## 前置依赖

### 1. PMT 权限

联系 **Ron** 开通 PMT 系统的 pipeline 读取权限，否则 API 无法拉取数据。

### 2. PMT API Key

联系 **Ron** 获取 API Key，然后在 `.claude/settings.json` 中配置 PMT MCP Server：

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

或复制 `.env.example` 为 `.env` 填入 Key：
```bash
cp .env.example .env
# 编辑 .env 填入 PMT_API_KEY
```

PMT MCP 提供以下工具：
- `foundation.pmt.query-pipeline` — action=list 获取全量列表，action=detail 获取详情

### 3. send-email Skill

必须安装 `send-email` Skill 并配置发件账号。在 `send-email` Skill 目录下编辑 `.env`：

```bash
SMTP_USERNAME=your-email@cn.mcd.com
SMTP_PASSWORD=your_app_password
```

### 4. mcd-html-ppt Skill

必须安装 `mcd-html-ppt` Skill，提供 PPT 模板和品牌规范。

### 5. Python 环境

- Python 3.9+
- curl（命令行 HTTP 客户端）

## 快速开始

### 方式一：Claude Code Skill（推荐）

1. 将 `pmt-pipeline-sync/` 放到 `.claude/skills/` 目录下
2. 确保 PMT MCP 已在 `.claude/settings.json` 中配置
3. 在 Claude Code 对话中说：

```
同步 pipeline
检测 PMT 变更
重建 pipeline PPT
```

Skill 会自动执行完整流程：拉取数据 → 生成 PPT → 交付文件。

### 方式二：命令行脚本

```bash
# 1. 设置环境变量
export PMT_API_KEY="pk_your_key_here"

# 2. 一键生成 PPT
python3 scripts/build.py --outdir Pipeline_One_Page

# 3. 分步执行
python3 scripts/fetch_details.py config/pipeline_ids.json config/detail_data.json
python3 scripts/gen_slides.py config/detail_data.json --output config/slides.html
# 然后手动拼接 config/slides.html 到 resources/template.html 的 <!-- SLIDES_HERE --> 位置
# 并将 resources/decor/ 和 resources/endings/ 复制到输出目录
```

## 配置定时任务

通过 Claude Code Cron 定时触发：

```json
{
  "title": "PMT Pipeline 每周同步",
  "prompt": "执行 pmt-pipeline-sync，读取 PMT 全量 27 Strategic pipeline 数据，生成 Pipeline One Page PPT，完成后发送邮件通知。",
  "schedule_type": "cron",
  "cron_expression": "0 9 * * 5",
  "timezone": "Asia/Shanghai",
  "task_type": "skill",
  "skill_name": "pmt-pipeline-sync"
}
```

## 自定义 Pipeline 列表

编辑 `config/pipeline_ids.json`，添加或删除 pipeline ID：

```json
[1108, 1112, 1113, 1073, ...]
```

编辑 `scripts/gen_slides.py` 中的 `PIPELINES` 列表，修改每个 pipeline 的显示名称、Value Chain、Big Bet 等信息。

## PPT 输出格式

每页三列布局：

```
┌──────────────────────────────────────────────────────┐
│  [Pipeline Name]                          [Big Bet]   │
│  Pipeline Owner: xxx  Biz Owner: xxx  Status: xxx    │
├──────────────┬──────────────────┬────────────────────┤
│  背景和痛点   │      目标         │       范围          │
│  · painpoint1 │  · objective 1   │  · scope 1          │
│  · painpoint2 │  · objective 2   │  · scope 2          │
│  · ...        │  · ...           │  · ...              │
└──────────────┴──────────────────┴────────────────────┘
```

- 品牌规范：麦当劳金 #FFBC0D + 红 #DB0007 + 白底
- 横向翻页：← → 键翻页，ESC 索引
- 按 Value Chain 分组，每个 VC 有独立子目录页

## 配置邮件通知

### 收件人

编辑 `config/page-config.yaml`，修改 `notification.email_to`：

```yaml
notification:
  email_to: your-email@cn.mcd.com   # 改为你的邮箱
```

### 发件人

发件账号通过 `send-email` Skill 配置。在 `send-email` Skill 目录下编辑 `.env`：

```bash
SMTP_USERNAME=your-email@cn.mcd.com
SMTP_PASSWORD=your_app_password
```

支持多账号，详见 send-email Skill 文档。

## 已知限制

- **背景和痛点**：`background_painpoints`（从 `detail` action）直接用作 PPT 左列。缺失时用 `pipeline_description` 兜底。
- **变更检测**：当前版本通过对比快照识别变更，首次运行需初始化快照。
- **list vs detail 字段差异**：`pipeline_lead` 在 list 中为显示名（如 `"Fred Wang(王伟)"`），detail 中为用户名（如 `"cn-fredwang"`）。`big_bets` 在 list 中为数组，detail 中可能为空。`tollgates_info` 仅在 list 中返回。

## 依赖的外部 Skill

- **mcd-html-ppt**：提供 HTML PPT 模板和品牌规范（template.html、CSS 类名体系、翻页 JS）

## 维护者

本 Skill 由 AI Agent 自动生成和维护。如有问题请联系 Ron。