#!/usr/bin/env python3
"""生成 Pipeline One Page HTML PPT 幻灯片。

用法：
    python3 gen_slides.py <detail_data.json> [--output slides.html] [--template template.html]

输入：detail_data.json — 由 fetch_details.py 生成的 pipeline 详情数据
    格式: { "pipeline_id": { "name": "...", "painpoints": "...", "objective": "...", "scope": "..." } }
    字段来源: 全部来自 PMT MCP detail action，映射关系见 fetch_details.py 文档注释

输出：slides.html — 包含所有 <section> 标签的幻灯片内容
    三列布局: 左列 painpoints（背景和痛点） / 中列 objective（目标） / 右列 scope（范围）
"""

import json, html, sys, os
from collections import OrderedDict

# ============================================================
# Pipeline 数据定义（按 Value Chain 分组，按 Big Bet 排序）
# 格式：(pipeline_id, name, value_chain, status, pipeline_lead, budget_owner, big_bet)
# 编辑此列表以增减 pipeline
# ============================================================
PIPELINES = [
    # === 2C - To Consumer ===
    ("1112","DMP2.0 公域投放数据管理平台","2C - To Consumer","预算申请中","Johnny Lu(卢介正)","Johnny Lu(卢介正)","27-01 Traffic Intelligence Hub"),
    ("1113","Delta Ecosystem Platform","2C - To Consumer","预算申请中","Tony Wu(吴涛)","Tony Wu(吴涛)","27-01 Traffic Intelligence Hub"),
    ("1073","Traffic Management System","2C - To Consumer","预算申请中","Helen Lei(雷慧雯)","Johnny Lu(卢介正)","27-01 Traffic Intelligence Hub"),
    ("1111","Traffic Management System-2027","2C - To Consumer","预算申请中","Johnny Lu(卢介正)","Johnny Lu(卢介正)","27-01 Traffic Intelligence Hub"),
    ("1108","Traffic Visibility","2C - To Consumer","预算申请中","Susan Wang(王夙青)","Susan Wang(王夙青)","27-01 Traffic Intelligence Hub"),
    ("1097","CMA Next","2C - To Consumer","预算申请中","Susan Wang(王夙青)","Susan Wang(王夙青)","27-02 Adaptive Experience Engine"),
    ("1114","CRM2.0&个性化实时决策引擎","2C - To Consumer","预算申请中","Rachel Wang(王芸)","Rachel Wang(王芸)","27-02 Adaptive Experience Engine"),
    ("1115","Loyalty & OMM-2027","2C - To Consumer","预算申请中","Susan Wang(王夙青)","Susan Wang(王夙青)","27-02 Adaptive Experience Engine"),
    ("1100","Main Campaign","2C - To Consumer","预算申请中","Susan Wang(王夙青)","Susan Wang(王夙青)","27-02 Adaptive Experience Engine"),
    ("1099","麦麦周末/Breakfast","2C - To Consumer","预算申请中","Susan Wang(王夙青)","Susan Wang(王夙青)","27-02 Adaptive Experience Engine"),
    ("1104","MCD RGM platform","2C - To Consumer","预算申请中","Rachel Wang(王芸)","Rachel Wang(王芸)","27-03 Revenue Optimization Core"),
    ("1103","Offer Governance","2C - To Consumer","预算申请中","Betty Yang(杨静)","Betty Yang(杨静)","27-03 Revenue Optimization Core"),
    ("1107","DMB 2.0-2027","2C - To Consumer","预算申请中","Robin Miao(苗斌斌)","Robin Miao(苗斌斌)","27-04 Intelligent Fulfillment Loop"),
    ("1102","Fast_动态运费&智能投流","2C - To Consumer","预算申请中","Rachel Wang(王芸)","Rachel Wang(王芸)","27-04 Intelligent Fulfillment Loop"),
    ("1101","MACE","2C - To Consumer","预算申请中","Helen Lei(雷慧雯)","Tony Wu(吴涛)","27-04 Intelligent Fulfillment Loop"),
    ("1105","MDS_门店履约智慧运营","2C - To Consumer","预算申请中","Rachel Wang(王芸)","Rachel Wang(王芸)","27-04 Intelligent Fulfillment Loop"),
    ("1110","ROA","2C - To Consumer","预算申请中","Robin Miao(苗斌斌)","Robin Miao(苗斌斌)","27-04 Intelligent Fulfillment Loop"),
    ("1109","Table Service","2C - To Consumer","预算申请中","Robin Miao(苗斌斌)","Robin Miao(苗斌斌)","27-04 Intelligent Fulfillment Loop"),
    ("1106","eProduction3","2C - To Consumer","预算申请中","Robin Miao(苗斌斌)","Robin Miao(苗斌斌)","27-04 Intelligent Fulfillment Loop"),
    ("1129","CNN & CNN Agent","2C - To Consumer","Pipeline申请中","Susan Wang(王夙青)","Susan Wang(王夙青)","27-05 Agentic Operation"),
    ("1128","CRM Agent","2C - To Consumer","Pipeline申请中","Rachel Wang(王芸)","Rachel Wang(王芸)","27-05 Agentic Operation"),
    ("1126","DELTA Agent","2C - To Consumer","预算申请中","Tony Wu(吴涛)","Tony Wu(吴涛)","27-05 Agentic Operation"),
    ("1125","Smart Campaign","2C - To Consumer","预算申请中","Betty Yang(杨静)","Betty Yang(杨静)","27-05 Agentic Operation"),
    ("1127","（Traffic）Insight Agent","2C - To Consumer","Pipeline申请中","Johnny Lu(卢介正)","Johnny Lu(卢介正)","27-05 Agentic Operation"),

    # === 2S - To Store ===
    ("1045","OPS-智能运营管理体系","2S - To Store","预算申请中","Steven Lv(吕孝欣)","Steven Lv(吕孝欣)","27-06 Digital Store Operation"),
    ("1044","场-设备与IoT智能运营","2S - To Store","预算申请中","Steven Lv(吕孝欣)","Steven Lv(吕孝欣)","27-06 Digital Store Operation"),
    ("1046","门店创新与能力孵化","2S - To Store","预算申请中","Steven Lv(吕孝欣)","Steven Lv(吕孝欣)","27-06 Digital Store Operation"),
    ("1048","Nexus (Agent Skills)","2S - To Store","预算申请中","Steven Lv(吕孝欣)","Steven Lv(吕孝欣)","27-07 Intelligent Store Operation"),
    ("1047","Store Agent系统建设","2S - To Store","预算申请中","Steven Lv(吕孝欣)","Steven Lv(吕孝欣)","27-07 Intelligent Store Operation"),

    # === 2E - To Enterprise ===
    ("1054","P2 - 供应链物流智能化","2E - To Enterprise","预算申请中","Ke Xue(薛轲)","Kelly Chen(陈家仪)","27-08 E2E Smart Supply Chain"),
    ("1056","P3 - 供应链供应商生态协同","2E - To Enterprise","预算申请中","Kelly Chen(陈家仪)","Kelly Chen(陈家仪)","27-08 E2E Smart Supply Chain"),
    ("1055","S&OP - 供应链需求计划智能化","2E - To Enterprise","预算申请中","Kelly Chen(陈家仪)","Kelly Chen(陈家仪)","27-08 E2E Smart Supply Chain"),
    ("1058","审计中心 - 审计数字化与内控体系升级","2E - To Enterprise","预算申请中","Yuling Lu(陆钰灵)","Kelly Chen(陈家仪)","27-09 Finance Modernization With AI"),
    ("1079","财务分析与计划中心 - 资源分配预算管控 - IPA","2E - To Enterprise","预算申请中","Bubble Li(李慧敏)","Kelly Chen(陈家仪)","27-09 Finance Modernization With AI"),
    ("1057","采购中心 - 全链路协同建设","2E - To Enterprise","预算申请中","Emma Zhang(张倩)","Kelly Chen(陈家仪)","27-09 Finance Modernization With AI"),
    ("1059","Process AI Ready","2E - To Enterprise","待创建","Emma Zhang(张倩)","Kelly Chen(陈家仪)","27-10 Process AI Ready"),

    # === IT Foundation ===
    ("1041","CCC Next","IT Foundation","预算申请中","Fang Fang(方芳)","Xun Song(宋勋)","27-11 Experience Council & IT Operation Platform"),
    ("1065","Business Risk Enforcement and Anti-Fraud","IT Foundation","预算申请中","Sona Yuan(袁学敏)","Roger Wu(吴磊)","27-12 MEE - Security, Stability & Efficiency"),
    ("1064","Cloud & AI Observability and Governance","IT Foundation","预算申请中","David Zhao(赵惟逸)","Roger Wu(吴磊)","27-12 MEE - Security, Stability & Efficiency"),
    ("1067","online realtime data solution","IT Foundation","预算申请中","Xiao Qiu(邱晓)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1138","建设应急响应平台-2027","IT Foundation","预算申请中","Danny Wang(王丹)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1140","指标平台和资产治理升级-2027","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1137","提升系统稳健性-2027","IT Foundation","预算申请中","Billy Bai(白宇)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1141","数据仓库升级治理-2027","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1066","数据服务平台升级","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1068","数据统一鉴权体系和管理中心","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1139","覆盖前端&后端的可观测平台-2027","IT Foundation","预算申请中","Neo Cheng(程清)","Jin Yao(姚进)","27-12 MEE - Security, Stability & Efficiency"),
    ("1069","Drive Scalable AI-Native Foundation Transformation","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-13 Intelligent Foundation"),
    ("1143","Insight Agent-2027","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-13 Intelligent Foundation"),
    ("1142","ML Foundation-2027","IT Foundation","预算申请中","Jin Yao(姚进)","Jin Yao(姚进)","27-13 Intelligent Foundation"),
]

VC_NAMES = {
    '2C - To Consumer': '2C · To Consumer',
    '2S - To Store': '2S · To Store',
    '2E - To Enterprise': '2E · To Enterprise',
    'IT Foundation': 'IT Foundation',
}


def fmt_text(text):
    """将文本格式化为 bullet 列表 HTML"""
    if not text or text.strip() in ('待更新', '-'):
        return '<div style="color:var(--ink);opacity:.4">待更新</div>'
    lines = [l.strip() for l in text.replace('\r\n','\n').replace('\r','\n').split('\n') if l.strip()]
    if not lines:
        return '<div style="color:var(--ink);opacity:.4">暂无数据</div>'
    result = []
    for line in lines:
        line = line.lstrip('-•· \t')
        if line:
            result.append(f'<div style="margin-bottom:.5vh">• {html.escape(line)}</div>')
    return '\n'.join(result) if result else '<div style="color:var(--ink);opacity:.4">暂无数据</div>'


def build_slides(detail_data, output_path):
    """生成完整的幻灯片 HTML 内容"""
    # 按 VC 分组
    groups = OrderedDict()
    for p in PIPELINES:
        vc = p[2]
        bb = p[6]
        if vc not in groups:
            groups[vc] = OrderedDict()
        if bb not in groups[vc]:
            groups[vc][bb] = []
        groups[vc][bb].append(p)

    # 计算页码
    page_map = {}
    slide_num = 2  # 1 = 总目录, 2 = 第一个 VC 子目录
    for vc, bbs in groups.items():
        page_map[(vc, '__subdir__')] = slide_num
        slide_num += 1
        for bb, items in bbs.items():
            for i, item in enumerate(items):
                page_map[(vc, bb, i)] = slide_num
                slide_num += 1

    total_slides = slide_num  # 最后一个 slide_num 是致谢页

    slides = []

    # ====== 第 1 页：总目录 ======
    toc = '''<section class="slide light">
  <div class="chrome"><span>Pipeline One Page</span><span>2026.08.10</span></div>
  <div class="h-xl" style="margin-bottom:5vh">目录 · 27 Strategic Pipelines</div>
  <div class="frame">
    <div class="col" style="gap: 4vh; flex: 1; justify-content: center">\n'''

    seq = 0
    for vc, bbs in groups.items():
        seq += 1
        total_in_vc = sum(len(items) for items in bbs.values())
        start_page = page_map[(vc, '__subdir__')]
        toc += f'''      <div class="row" style="align-items:center;gap:2vw;cursor:pointer" onclick="go({start_page})">
        <div class="num-circle num-gold" style="width:3vw;height:3vw;font-size:1.4vw">{seq}</div>
        <div style="flex:1">
          <div class="h-md" style="margin-bottom:.5vh">{VC_NAMES.get(vc, vc)}</div>
          <div class="body" style="font-size:max(12px,.95vw);opacity:.55">{total_in_vc} 个 Pipeline</div>
        </div>
        <div style="font-family:var(--mono);font-size:max(14px,1.1vw);opacity:.4;letter-spacing:.1em">{start_page}</div>
      </div>\n'''

    toc += f'''    </div>
  </div>
  <div class="foot"><span>PMT → Pipeline One Page</span><span>1 / {total_slides}</span></div>
</section>'''
    slides.append(toc)

    # ====== 每个 Value Chain：子目录 + 正文页 ======
    for vc, bbs in groups.items():
        subdir_page = page_map[(vc, '__subdir__')]

        # 子目录页
        sub = f'''<!-- {VC_NAMES.get(vc, vc)} 子目录 -->
<section class="slide light">
  <div class="chrome"><span>Pipeline One Page</span><span>{VC_NAMES.get(vc, vc)}</span></div>
  <div class="h-xl" style="margin-bottom:3vh">{VC_NAMES.get(vc, vc)}</div>
  <div class="frame" style="overflow-y:auto">
    <div class="col" style="gap:2.5vh">\n'''

        sub_seq = 0
        for bb, items in bbs.items():
            bb_short = bb.replace('27-','').replace('​','')
            sub += f'''      <div>
        <div class="meta" style="margin-bottom:1vh;opacity:.5;font-size:max(10px,.7vw)">{bb_short}</div>
        <div class="col" style="gap:.6vh">\n'''
            for i, item in enumerate(items):
                sub_seq += 1
                pid, name, _, status, lead, budget, _ = item
                sn = page_map[(vc, bb, i)]
                sub += f'''          <div class="row" style="align-items:center;gap:.8vw;cursor:pointer;padding:.2vh 0" onclick="go({sn})">
            <div class="num-circle num-gold" style="width:1.6vw;height:1.6vw;font-size:.75vw;flex-shrink:0">{sub_seq}</div>
            <div style="font-size:max(12px,.95vw);color:var(--ink);opacity:.85;flex:1">{html.escape(name)}</div>
            <div style="font-size:max(9px,.65vw);opacity:.4;margin-right:.5vw">{html.escape(status)}</div>
            <div style="font-family:var(--mono);font-size:max(10px,.7vw);opacity:.35">{sn}</div>
          </div>\n'''
            sub += '        </div>\n      </div>\n'

        sub += f'''    </div>
  </div>
  <div class="foot"><span>{VC_NAMES.get(vc, vc)}</span><span>{subdir_page} / {total_slides}</span></div>
</section>'''
        slides.append(sub)

        # 正文页
        for bb, items in bbs.items():
            for i, p in enumerate(items):
                pid, name, vc_raw, status, lead, budget, bb_raw = p
                d = detail_data.get(pid, {})
                # 字段来源：PMT MCP detail action
                # painpoints ← background_painpoints（缺失时 fetch_details.py 已用 pipeline_description 兜底）
                painpoints = d.get('painpoints', '')
                obj = d.get('objective', '')
                scope = d.get('scope', '')
                sn = page_map[(vc, bb, i)]

                slide = f'''<!-- {html.escape(name)} -->
<section class="slide light">
  <div class="chrome">
    <span>{VC_NAMES.get(vc_raw, vc_raw)}</span>
    <span>{bb_raw.replace(chr(8203),'')}</span>
  </div>
  <div style="font-family:var(--font-zh);font-weight:900;font-size:3vw;color:var(--ink);line-height:1.15;margin-bottom:1vh">
    {html.escape(name)}
  </div>
  <div style="display:flex;gap:2.5vw;margin-bottom:2vh;align-items:center;flex-wrap:wrap">
    <div style="display:flex;align-items:center;gap:.5vw;background:var(--card-bg);padding:.7vh 1.2vw;border-radius:6px">
      <span style="font-family:var(--mono);font-size:max(9px,.7vw);letter-spacing:.16em;text-transform:uppercase;opacity:.5">Pipeline Owner</span>
      <span style="font-family:var(--font-zh);font-weight:700;font-size:max(13px,1vw);color:var(--ink)">{html.escape(lead)}</span>
    </div>
    <div style="display:flex;align-items:center;gap:.5vw;background:var(--card-bg);padding:.7vh 1.2vw;border-radius:6px">
      <span style="font-family:var(--mono);font-size:max(9px,.7vw);letter-spacing:.16em;text-transform:uppercase;opacity:.5">Biz Owner</span>
      <span style="font-family:var(--font-zh);font-weight:700;font-size:max(13px,1vw);color:var(--ink)">{html.escape(budget)}</span>
    </div>
    <div style="background:var(--brand);padding:.5vh 1vw;border-radius:4px;font-family:var(--mono);font-size:max(9px,.65vw);letter-spacing:.1em;color:var(--ink);font-weight:600">
      {html.escape(status)}
    </div>
  </div>
  <div class="frame">
    <div class="grid-3" style="flex:1;align-content:start;gap:1.5vw">
      <div style="display:flex;flex-direction:column;gap:.8vh;height:100%">
        <div style="background:var(--card-bg);border-radius:6px;padding:1vh 1.5vw;text-align:center">
          <span style="font-family:var(--font-zh);font-weight:700;font-size:1.1vw;color:var(--ink)">背景和痛点</span>
        </div>
        <div style="font-size:max(12px,.95vw);line-height:1.7;overflow-y:auto;flex:1;color:var(--ink);opacity:.85">
          {fmt_text(painpoints)}
        </div>
      </div>
      <div style="display:flex;flex-direction:column;gap:.8vh;height:100%">
        <div style="background:var(--card-bg);border-radius:6px;padding:1vh 1.5vw;text-align:center">
          <span style="font-family:var(--font-zh);font-weight:700;font-size:1.1vw;color:var(--ink)">目标</span>
        </div>
        <div style="font-size:max(12px,.95vw);line-height:1.7;overflow-y:auto;flex:1;color:var(--ink);opacity:.85">
          {fmt_text(obj)}
        </div>
      </div>
      <div style="display:flex;flex-direction:column;gap:.8vh;height:100%">
        <div style="background:var(--card-bg);border-radius:6px;padding:1vh 1.5vw;text-align:center">
          <span style="font-family:var(--font-zh);font-weight:700;font-size:1.1vw;color:var(--ink)">范围</span>
        </div>
        <div style="font-size:max(12px,.95vw);line-height:1.7;overflow-y:auto;flex:1;color:var(--ink);opacity:.85">
          {fmt_text(scope)}
        </div>
      </div>
    </div>
  </div>
  <div class="foot"><span>{VC_NAMES.get(vc_raw, vc_raw)} · {bb_raw.replace(chr(8203),'')}</span><span>{sn} / {total_slides}</span></div>
</section>
'''
                slides.append(slide)

    # 致谢页
    slides.append(f'''<!-- 致谢 -->
<section class="slide hero light no-cheese" style="background:var(--brand);justify-content:center;align-items:center;text-align:center">
  <img src="endings/thankyou.svg" alt="" style="height:18vh;margin-bottom:4vh">
  <div class="h-xl" style="margin-bottom:2vh">Thank You</div>
  <div class="lead" style="opacity:.7">Pipeline One Page · 2026.08.10</div>
  <div class="meta" style="margin-top:2vh;opacity:.5">50 个 27 Strategic Pipelines · 按 Value Chain 分组</div>
  <div class="meta" style="margin-top:1vh;opacity:.35">PMT → Pipeline One Page · 自动同步</div>
</section>''')

    result = '\n'.join(slides)
    with open(output_path, 'w') as f:
        f.write(result)
    print(f'Generated {total_slides} slides → {output_path}')
    print(f'Structure: 1 总目录 + {len(groups)} VC子目录 + {len(PIPELINES)} 正文 + 1 致谢 = {total_slides}')
    return total_slides


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(f'Usage: {sys.argv[0]} <detail_data.json> [--output slides.html]')
        sys.exit(1)

    data_file = sys.argv[1]
    output_path = 'slides.html'
    if '--output' in sys.argv:
        idx = sys.argv.index('--output')
        output_path = sys.argv[idx + 1]

    with open(data_file) as f:
        details = json.load(f)

    build_slides(details, output_path)