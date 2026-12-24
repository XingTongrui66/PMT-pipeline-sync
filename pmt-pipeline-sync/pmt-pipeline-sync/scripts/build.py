#!/usr/bin/env python3
"""一键生成 Pipeline One Page HTML PPT + 自动邮件通知。

流程：
    1. fetch_details.py — 从 PMT MCP 拉取 pipeline 详情
    2. gen_slides.py — 生成 slides HTML
    3. 拼接 template.html + slides HTML → 完整 PPT
    4. 复制资源文件（decor/、endings/）到输出目录
    5. 更新 <title> 为实际 PPT 标题
    6. 邮件通知（发送变更摘要 + PPT 附件）

用法：
    python3 build.py [--outdir output_dir] [--ids pipeline_ids.json] [--no-email]

环境变量：
    PMT_API_KEY — PMT MCP 认证密钥（必填）
"""

import subprocess, sys, os, shutil, re, yaml
from datetime import date

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(SCRIPT_DIR)
RESOURCES_DIR = os.path.join(SKILL_DIR, 'resources')

# 说明页链接
USER_GUIDE_URL = "https://note.mcd.ai/s/strategy/p/-460cd266"


def load_env():
    """从 .env 文件加载环境变量，并注入到子进程环境"""
    env_file = os.path.join(SKILL_DIR, '.env')
    if os.path.exists(env_file):
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, val = line.split('=', 1)
                    key, val = key.strip(), val.strip()
                    os.environ[key] = val  # 后面覆盖前面


def send_email(outdir, slide_count):
    """发送邮件通知"""
    config_file = os.path.join(SKILL_DIR, 'config', 'page-config.yaml')
    try:
        with open(config_file) as f:
            config = yaml.safe_load(f)
    except Exception:
        print('  ⚠ 无法读取 page-config.yaml，跳过邮件发送')
        return

    email_to = config.get('notification', {}).get('email_to', '')
    if not email_to or email_to == 'your-email@cn.mcd.com':
        print(f'  ⚠ 收件人未配置（当前为默认值），跳过邮件发送。请在 config/page-config.yaml 中设置 email_to')
        return

    # 检查 send-email 是否已配置
    send_email_dir = os.path.join(os.path.dirname(SKILL_DIR), 'send-email')
    send_email_env = os.path.join(send_email_dir, '.env')
    if not os.path.exists(send_email_env):
        print(f'  ⚠ send-email 未配置（缺少 .env），跳过邮件发送。请在 send-email/.env 中配置 SMTP 账号')
        return
    with open(send_email_env) as f:
        env_content = f.read()
    if 'SMTP_USERNAME=your-email' in env_content or 'SMTP_PASSWORD=your_password' in env_content:
        print(f'  ⚠ send-email 账号未配置（仍为默认值），跳过邮件发送。请在 send-email/.env 中配置 SMTP 账号')
        return

    today = date.today().strftime('%Y-%m-%d')
    body = f"""# Pipeline One Page 同步报告

**同步时间**：{today}
**总计 Pipeline**：{slide_count - 6} 个（首次运行为全量）

📎 PPT 文件已附上，共 {slide_count} 页。

---
🤖 本邮件由 AI Agent 自动发送
"""
    body_file = os.path.join(SKILL_DIR, 'config', '_email_body.md')
    with open(body_file, 'w') as f:
        f.write(body)

    send_email_script = os.path.join(os.path.dirname(SKILL_DIR), 'send-email', 'scripts', 'send_email.py')
    if not os.path.exists(send_email_script):
        # 尝试其他路径
        send_email_script = os.path.join(SKILL_DIR, '..', 'send-email', 'scripts', 'send_email.py')
    if not os.path.exists(send_email_script):
        print('  ⚠ 找不到 send-email 脚本，跳过邮件发送')
        return

    try:
        subprocess.run([
            sys.executable, send_email_script,
            '--to', email_to,
            '--subject', f'📊 Pipeline One Page 同步 · {today}',
            '--body-file', body_file,
            '--attach', os.path.join(outdir, 'index.html'),
        ], check=True)
        print(f'  → 邮件已发送至 {email_to}')
    except subprocess.CalledProcessError:
        print('  ⚠ 邮件发送失败，请检查 send-email 配置')
    finally:
        if os.path.exists(body_file):
            os.remove(body_file)


def main():
    # 加载 .env 配置
    load_env()

    outdir = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--outdir' else 'Pipeline_One_Page'
    ids_file = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == '--ids' else os.path.join(SKILL_DIR, 'config', 'pipeline_ids.json')
    skip_email = '--no-email' in sys.argv

    today = date.today().strftime('%Y.%m.%d')

    # 首次使用时提醒查看说明页
    print(f'📖 使用说明：{USER_GUIDE_URL}')
    print(f'   安装后建议先查看上述页面，了解触发词、配置步骤和注意事项。')
    print()

    # Step 1: 拉取详情
    detail_file = os.path.join(SKILL_DIR, 'config', 'detail_data.json')
    print('Step 1/5: 从 PMT 拉取 pipeline 详情...')
    subprocess.run([sys.executable, os.path.join(SCRIPT_DIR, 'fetch_details.py'), ids_file, detail_file], check=True, env=os.environ.copy())

    # Step 2: 生成 slides HTML
    slides_file = os.path.join(SKILL_DIR, 'config', 'slides.html')
    print('Step 2/5: 生成 slides HTML...')
    subprocess.run([sys.executable, os.path.join(SCRIPT_DIR, 'gen_slides.py'), detail_file, '--output', slides_file], check=True, env=os.environ.copy())

    # Step 3: 拼接 + 复制资源
    os.makedirs(outdir, exist_ok=True)
    output_html = os.path.join(outdir, 'index.html')

    print('Step 3/5: 拼接模板 + 复制资源...')
    template = os.path.join(RESOURCES_DIR, 'template.html')
    with open(template) as f:
        tmpl = f.read()
    with open(slides_file) as f:
        slides = f.read()

    marker = '<!-- SLIDES_HERE -->'
    if marker not in tmpl:
        print('Error: template.html 中缺少 <!-- SLIDES_HERE --> 标记', file=sys.stderr)
        sys.exit(1)

    top = tmpl.split(marker)[0]
    bottom = tmpl.split(marker)[1]
    html = top + '\n' + slides + '\n' + bottom

    # Step 4: 更新标题
    slide_count = html.count('<section ')
    title = f'Pipeline One Page · {today} ({slide_count} slides)'
    html = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', html)

    with open(output_html, 'w') as f:
        f.write(html)

    # 复制资源文件夹
    for subdir in ['decor', 'endings']:
        src = os.path.join(RESOURCES_DIR, subdir)
        dst = os.path.join(outdir, subdir)
        if not os.path.exists(src):
            os.makedirs(src, exist_ok=True)
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)

    print(f'Step 4/5: PPT 已生成 → {outdir}/index.html')
    print(f'  → 共 {slide_count} 页（1 总目录 + 4 VC子目录 + 50 正文 + 1 致谢）')

    # Step 5: 邮件通知
    print('Step 5/5: 发送邮件通知...')
    if not skip_email:
        send_email(outdir, slide_count)
    else:
        print('  (已跳过)')


if __name__ == '__main__':
    main()