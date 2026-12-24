#!/usr/bin/env python3
"""
extract_pptx.py — 从 PPTX 文件提取结构化内容 + 图片
用法: python3 extract_pptx.py <input.pptx> <output_dir>

输出:
  output_dir/slides.json   — 每页的文本、布局、图片引用
  output_dir/images/        — 提取出的所有图片
"""

import sys
import os
import json
import re
import hashlib
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.enum.shapes import MSO_SHAPE_TYPE
except ImportError:
    print("❌ 需要安装 python-pptx: pip3 install python-pptx Pillow")
    sys.exit(1)


def extract_text_from_shape(shape):
    """从 shape 中提取文本，保留段落结构"""
    if not shape.has_text_frame:
        return []
    paragraphs = []
    for para in shape.text_frame.paragraphs:
        text = para.text.strip()
        if text:
            paragraphs.append(text)
    return paragraphs


def classify_placeholder(shape):
    """判断 placeholder 类型"""
    if shape.is_placeholder:
        ph = shape.placeholder_format
        idx = ph.idx
        # 0 = title, 1 = body/content, 10 = subtitle, 12 = slide number, 13 = date
        if idx == 0:
            return "title"
        elif idx == 1:
            return "body"
        elif idx == 10:
            return "subtitle"
        elif idx in (12, 13, 14):
            return "meta"
    return "other"


def extract_images(slide, slide_index, output_dir):
    """提取 slide 中的所有图片"""
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    image_paths = []
    img_count = 0

    for shape in slide.shapes:
        # 图片 shape
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            img_count += 1
            image = shape.image
            ext = image.content_type.split("/")[-1]
            if ext == "jpeg":
                ext = "jpg"
            filename = f"{slide_index:02d}-{img_count}.{ext}"
            filepath = os.path.join(images_dir, filename)
            with open(filepath, "wb") as f:
                f.write(image.blob)
            image_paths.append(f"images/{filename}")

        # 组合 shape 中可能有图片
        elif shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            for s in shape.shapes:
                if s.shape_type == MSO_SHAPE_TYPE.PICTURE:
                    img_count += 1
                    image = s.image
                    ext = image.content_type.split("/")[-1]
                    if ext == "jpeg":
                        ext = "jpg"
                    filename = f"{slide_index:02d}-{img_count}.{ext}"
                    filepath = os.path.join(images_dir, filename)
                    with open(filepath, "wb") as f:
                        f.write(image.blob)
                    image_paths.append(f"images/{filename}")

    return image_paths


def detect_bullet_points(shape):
    """检测是否为项目符号列表"""
    if not shape.has_text_frame:
        return []
    bullets = []
    for para in shape.text_frame.paragraphs:
        text = para.text.strip()
        if not text:
            continue
        level = para.level or 0
        # 有缩进级别 或 以常见符号开头
        if level > 0 or text.startswith(("•", "-", "·", "▪", "►", "→")):
            bullets.append(text.lstrip("•-·▪►→ "))
        else:
            # Check XML for bullet formatting
            pPr = para._p.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}buChar')
            if pPr is not None:
                bullets.append(text)
    return bullets


def has_numbers(texts):
    """检测文本中是否包含显著数字（用于判断数据页）"""
    num_pattern = re.compile(r'\d+[%％万亿K+]|\d{2,}')
    count = 0
    for t in texts:
        count += len(num_pattern.findall(t))
    return count >= 2


def detect_layout_hint(slide_data):
    """根据内容特征推断建议的 HTML 布局"""
    title = slide_data.get("title", "")
    body = slide_data.get("body", [])
    bullets = slide_data.get("bullet_points", [])
    images = slide_data.get("images", [])
    all_text = " ".join([title] + body + bullets)
    idx = slide_data.get("index", 0)
    layout_name = slide_data.get("layout_name", "").lower()

    # 第 1 页 → 封面
    if idx == 1 or "title slide" in layout_name or "封面" in layout_name:
        return "cover"

    # 最后一页 / 感谢页
    if any(kw in all_text for kw in ["谢谢", "Thank", "Q&A", "问答", "联系"]):
        return "closing"

    # 只有标题没有正文 → 幕封
    if title and not body and not bullets and not images:
        return "section_header"

    # 引用/金句
    if any(c in all_text for c in ['"', '"', '「', '」', '"']) and len(body) <= 2:
        return "big_quote"

    # 对比类
    if any(kw in all_text for kw in ["vs", "VS", "对比", "传统", "之前", "之后", "Before", "After"]):
        return "comparison"

    # 流程/步骤
    if any(kw in all_text for kw in ["步骤", "Step", "流程", "阶段", "Phase", "Stage"]):
        return "pipeline"

    # 数据页
    if has_numbers(body + bullets):
        return "data_stats"

    # 有图片
    if len(images) >= 3:
        return "image_grid"
    if len(images) >= 1 and (body or bullets):
        return "text_with_image"

    # 有项目符号
    if len(bullets) >= 3:
        return "pillar_cards"

    # 默认
    return "text_content"


def extract_pptx(pptx_path, output_dir):
    """主提取函数"""
    prs = Presentation(pptx_path)
    os.makedirs(output_dir, exist_ok=True)

    result = {
        "source_file": os.path.basename(pptx_path),
        "slide_width": prs.slide_width.inches if prs.slide_width else 13.33,
        "slide_height": prs.slide_height.inches if prs.slide_height else 7.5,
        "slide_count": len(prs.slides),
        "slides": []
    }

    # 尝试提取演示文稿标题
    if prs.slides:
        first_slide = prs.slides[0]
        for shape in first_slide.shapes:
            if classify_placeholder(shape) == "title":
                result["title"] = shape.text.strip()
                break

    for i, slide in enumerate(prs.slides, 1):
        slide_data = {
            "index": i,
            "title": "",
            "subtitle": "",
            "body": [],
            "bullet_points": [],
            "notes": "",
            "images": [],
            "has_table": False,
            "has_chart": False,
            "layout_name": slide.slide_layout.name if slide.slide_layout else "",
            "shape_count": len(slide.shapes)
        }

        # 提取文本
        for shape in slide.shapes:
            ph_type = classify_placeholder(shape)

            if ph_type == "title":
                slide_data["title"] = shape.text.strip()
            elif ph_type == "subtitle":
                slide_data["subtitle"] = shape.text.strip()
            elif ph_type == "body":
                texts = extract_text_from_shape(shape)
                slide_data["body"].extend(texts)
                bullets = detect_bullet_points(shape)
                slide_data["bullet_points"].extend(bullets)
            elif ph_type == "other" and shape.has_text_frame:
                texts = extract_text_from_shape(shape)
                if texts:
                    slide_data["body"].extend(texts)

            # 检测表格
            if shape.has_table:
                slide_data["has_table"] = True

            # 检测图表
            if shape.has_chart:
                slide_data["has_chart"] = True

        # 提取图片
        slide_data["images"] = extract_images(slide, i, output_dir)

        # 提取备注
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            slide_data["notes"] = slide.notes_slide.notes_text_frame.text.strip()

        # 推断布局
        slide_data["suggested_layout"] = detect_layout_hint(slide_data)

        result["slides"].append(slide_data)

    # 写入 JSON
    json_path = os.path.join(output_dir, "slides.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"✅ 提取完成!")
    print(f"   📄 {result['slide_count']} 页 slide")
    print(f"   📁 输出目录: {output_dir}")
    print(f"   📋 结构文件: {json_path}")

    img_dir = os.path.join(output_dir, "images")
    if os.path.exists(img_dir):
        img_count = len([f for f in os.listdir(img_dir) if not f.startswith(".")])
        print(f"   🖼️  提取图片: {img_count} 张")

    # 打印布局建议摘要
    print(f"\n📐 布局映射建议:")
    for s in result["slides"]:
        layout_emoji = {
            "cover": "🎬", "section_header": "📑", "data_stats": "📊",
            "text_with_image": "🖼️", "image_grid": "🖼️", "pipeline": "⚙️",
            "closing": "🎯", "big_quote": "💬", "comparison": "⚖️",
            "pillar_cards": "📋", "text_content": "📝"
        }
        emoji = layout_emoji.get(s["suggested_layout"], "📄")
        title_preview = s["title"][:30] if s["title"] else "(无标题)"
        print(f"   {emoji} P{s['index']:02d} [{s['suggested_layout']}] {title_preview}")

    return result


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法: python3 extract_pptx.py <input.pptx> <output_dir>")
        print("示例: python3 extract_pptx.py presentation.pptx ./output")
        sys.exit(1)

    pptx_path = sys.argv[1]
    output_dir = sys.argv[2]

    if not os.path.exists(pptx_path):
        print(f"❌ 文件不存在: {pptx_path}")
        sys.exit(1)

    extract_pptx(pptx_path, output_dir)
