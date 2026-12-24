---
name: send-email
description: Use when the user wants to send an email — including "发邮件", "send email", "邮件通知", "mail to", or any request to deliver content to someone via email.
---

# 发送邮件

## 两种使用场景

### 场景 A：手动发邮件

用户说"发邮件给 xxx" → 按下方流程走。

### 场景 B：Key Achievement 自动通知

Key Achievement 每次生成 PPT 后（无论是手动触发还是定时任务），自动调用本 skill 发送邮件通知。**无需用户手动操作。**

---

## 首次使用：配置你的邮箱

第一次用会提示你配置发件邮箱。只需要两个信息：

- **你的 Outlook/Office365 邮箱地址**（如 `you@cn.mcd.com`）
- **邮箱密码或应用专用密码**

> 如果你的邮箱开了二次验证，密码处填「应用专用密码」（App Password），在账号安全设置里生成。

配置过程不到 1 分钟，配一次以后都能用。

### 什么时候需要配置

- 你第一次说"发邮件" → 自动引导你配置
- 团队其他人第一次用 → 各配各的，互不干扰
- 你有多个邮箱（如工作邮箱 + 团队公共邮箱） → 可以配多个

## 发邮件流程

### Step 1：确认账号

如果还没配置过，会这样引导你：

> 你还没配置发件邮箱，需要花 1 分钟设置一下。
> 请提供：
> 1. 你的 Outlook 邮箱地址（如 ron.xing@cn.mcd.com）
> 2. 邮箱密码（开了二次验证的话，用应用专用密码）

拿到信息后写入 `.env`，然后校验：

```
python send-email/scripts/send_email.py --check
```

- `CHECK OK` → "账号已就绪，可以发邮件了"
- `CHECK FAILED` → "密码不对，检查一下是不是开了二次验证？开了的话需要用应用专用密码"

如果已经配过，直接列出可用账号：

```
python send-email/scripts/send_email.py --list-accounts
```

只有一个账号就直接用，有多个让用户选。

### Step 2：收集邮件信息

**缺什么问什么，尽量一次问全**。收件人和主题必须向用户确认，不能自己编。

- **收件人**（必填）
- **主题**（必填）
- **正文**（必填）：文字、图片、或现成的报告/网页文件
- **附件**（可选）
- **抄送/密送**（可选）

### Step 3：发送前确认

把摘要展示给用户确认：

> 确认发送吗？
> - 发件人：you@cn.mcd.com
> - 收件人：xxx
> - 主题：xxx
> - 正文：xxx（或 xxx.html）
> - 附件：xxx.pdf（如有）

用户确认后执行：

```
python send-email/scripts/send_email.py --to ... --subject ... ...
```

## 正文形态对照（内部参考，不向用户展示）

| 正文形态 | 用哪个参数 |
|----------|-----------|
| 纯文字 / Markdown | 短的用 `--body`；长的写 `.md` 后用 `--body-file` |
| 纯图片 | `--images`（图即正文） |
| 图文混排 / HTML | 写成 `.html` 后用 `--body-file` |
| 现成 HTML 报告 | `--body-file` 用原路径（不要拷到临时目录） |
| 现成 `.eml` 邮件 | `--eml` |

## 多账号配置

`.env` 格式（技能目录下）：

```
# 默认账号
SMTP_USERNAME=you@cn.mcd.com
SMTP_PASSWORD=your_password

# 额外账号（名称自定义）
SMTP_ACCOUNT_TEAM_USERNAME=team@cn.mcd.com
SMTP_ACCOUNT_TEAM_PASSWORD=your_password
```

## 常见错误

| 错误 | 原因 | 解决 |
|------|------|------|
| 认证失败 | 密码不对，或开了二次验证 | 用应用专用密码代替登录密码 |
| 连不上 | 网络限制 | 确认能访问 smtp.office365.com:587，可能需要 VPN |
| 图片/附件找不到 | 路径错误 | 改用绝对路径 |
| 收件方看到 HTML 源码 | 用 `--body` 传了 HTML | 改写成 `.html` 文件用 `--body-file` |
| 现成 HTML 图表不显示 | 拷到了临时目录 | 用原路径传 `--body-file` |