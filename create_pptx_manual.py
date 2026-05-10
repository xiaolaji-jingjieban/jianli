"""
Generate PPTX manually using zipfile + xml.etree.ElementTree
No external dependencies needed.
"""
import zipfile
import os
import io
import shutil
from xml.etree.ElementTree import Element, SubElement, tostring, register_namespace
from datetime import datetime

# Register namespaces for clean XML output
NSMAP = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
}
for prefix, uri in NSMAP.items():
    register_namespace(prefix, uri)

# Constants
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
CONTENT_TYPES = "http://schemas.openxmlformats.org/package/2006/content-types"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"

# Slide dimensions (16:9) in EMU
SLIDE_W = 12192000  # 13.333 inches
SLIDE_H = 6858000   # 7.5 inches

# Colors
BG_DARK = "0A0A0A"
ACCENT = "4F46E5"
WHITE = "FFFFFF"
GRAY = "737373"

def make_emu(inches):
    return int(inches * 914400)

def make_color(r, g, b):
    return f"{r:02X}{g:02X}{b:02X}"

def create_slide_xml(shapes, bg_color=None):
    """Create a slide XML with shapes"""
    sld = Element(f"{{{P}}}sld")

    cSld = SubElement(sld, f"{{{P}}}cSld")

    # Background
    if bg_color:
        bg = SubElement(cSld, f"{{{P}}}bg")
        bgPr = SubElement(bg, f"{{{P}}}bgPr")
        solidFill = SubElement(bgPr, f"{{{A}}}solidFill")
        srgbClr = SubElement(solidFill, f"{{{A}}}srgbClr")
        srgbClr.set("val", bg_color)

    spTree = SubElement(cSld, f"{{{P}}}spTree")

    # Group shape properties
    nvGrpSpPr = SubElement(spTree, f"{{{P}}}nvGrpSpPr")
    cNvPr = SubElement(nvGrpSpPr, f"{{{P}}}cNvPr")
    cNvPr.set("id", "1")
    cNvPr.set("name", "")
    cNvGrpSpPr = SubElement(nvGrpSpPr, f"{{{P}}}cNvGrpSpPr")
    nvPr = SubElement(nvGrpSpPr, f"{{{P}}}nvPr")

    grpSpPr = SubElement(spTree, f"{{{P}}}grpSpPr")
    xfrm = SubElement(grpSpPr, f"{{{A}}}xfrm")
    off = SubElement(xfrm, f"{{{A}}}off")
    off.set("x", "0")
    off.set("y", "0")
    ext = SubElement(xfrm, f"{{{A}}}ext")
    ext.set("cx", str(SLIDE_W))
    ext.set("cy", str(SLIDE_H))
    chOff = SubElement(xfrm, f"{{{A}}}chOff")
    chOff.set("x", "0")
    chOff.set("y", "0")
    chExt = SubElement(xfrm, f"{{{A}}}chExt")
    chExt.set("cx", str(SLIDE_W))
    chExt.set("cy", str(SLIDE_H))

    shape_id = 2
    for shape in shapes:
        sp = SubElement(spTree, f"{{{P}}}sp")

        nvSpPr = SubElement(sp, f"{{{P}}}nvSpPr")
        cNvPr2 = SubElement(nvSpPr, f"{{{P}}}cNvPr")
        cNvPr2.set("id", str(shape_id))
        cNvPr2.set("name", shape.get("name", f"Shape {shape_id}"))
        cNvSpPr = SubElement(nvSpPr, f"{{{P}}}cNvSpPr")
        nvPr2 = SubElement(nvSpPr, f"{{{P}}}nvPr")

        spPr = SubElement(sp, f"{{{P}}}spPr")

        # Position and size
        xfrm2 = SubElement(spPr, f"{{{A}}}xfrm")
        off2 = SubElement(xfrm2, f"{{{A}}}off")
        off2.set("x", str(make_emu(shape.get("x", 0))))
        off2.set("y", str(make_emu(shape.get("y", 0))))
        ext2 = SubElement(xfrm2, f"{{{A}}}ext")
        ext2.set("cx", str(make_emu(shape.get("w", 1))))
        ext2.set("cy", str(make_emu(shape.get("h", 1))))

        # Shape preset geometry
        prstGeom = SubElement(spPr, f"{{{A}}}prstGeom")
        prstGeom.set("prst", shape.get("preset", "rect"))
        avLst = SubElement(prstGeom, f"{{{A}}}avLst")

        # Fill
        if shape.get("fill"):
            solidFill = SubElement(spPr, f"{{{A}}}solidFill")
            srgbClr = SubElement(solidFill, f"{{{A}}}srgbClr")
            srgbClr.set("val", shape["fill"])

        # No line
        ln = SubElement(spPr, f"{{{A}}}ln")
        noFill = SubElement(ln, f"{{{A}}}noFill")

        # Text body
        if shape.get("text"):
            txBody = SubElement(sp, f"{{{P}}}txBody")
            bodyPr = SubElement(txBody, f"{{{A}}}bodyPr")
            bodyPr.set("wrap", "square")

            p = SubElement(txBody, f"{{{A}}}p")
            pPr = SubElement(p, f"{{{A}}}pPr")
            pPr.set("algn", shape.get("align", "l"))

            r = SubElement(p, f"{{{A}}}r")
            rPr = SubElement(r, f"{{{A}}}rPr")
            rPr.set("sz", str(int(shape.get("fontSize", 14) * 100)))
            rPr.set("b", "1" if shape.get("bold") else "0")

            solidFill2 = SubElement(rPr, f"{{{A}}}solidFill")
            srgbClr2 = SubElement(solidFill2, f"{{{A}}}srgbClr")
            srgbClr2.set("val", shape.get("color", WHITE))

            latin = SubElement(rPr, f"{{{A}}}latin")
            latin.set("typeface", "Microsoft YaHei")
            ea = SubElement(rPr, f"{{{A}}}ea")
            ea.set("typeface", "Microsoft YaHei")

            t = SubElement(r, f"{{{A}}}t")
            t.text = shape["text"]

        shape_id += 1

    return tostring(sld, encoding="unicode")

def create_presentation_xml(slide_count):
    """Create presentation.xml"""
    pres = Element(f"{{{P}}}presentation")

    sldIdLst = SubElement(pres, f"{{{P}}}sldIdLst")
    for i in range(1, slide_count + 1):
        sldId = SubElement(sldIdLst, f"{{{P}}}sldId")
        sldId.set("id", str(255 + i))
        sldId.set(f"{{{R}}}id", f"rId{i}")

    sldSz = SubElement(pres, f"{{{P}}}sldSz")
    sldSz.set("cx", str(SLIDE_W))
    sldSz.set("cy", str(SLIDE_H))
    sldSz.set("type", "screen16x9")

    return tostring(pres, encoding="unicode")

def create_slide_layout_xml():
    """Create a basic slide layout"""
    sldLayout = Element(f"{{{P}}}sldLayout")
    cSld = SubElement(sldLayout, f"{{{P}}}cSld")
    spTree = SubElement(cSld, f"{{{P}}}spTree")
    return tostring(sldLayout, encoding="unicode")

def create_slide_master_xml():
    """Create slide master"""
    sldMaster = Element(f"{{{P}}}sldMaster")
    cSld = SubElement(sldMaster, f"{{{P}}}cSld")
    spTree = SubElement(cSld, f"{{{P}}}spTree")
    return tostring(sldMaster, encoding="unicode")

def create_rels_xml(rels):
    """Create .rels XML"""
    relationships = Element("Relationships")
    relationships.set("xmlns", REL)
    for i, (rid, rtype, target) in enumerate(rels):
        rel = SubElement(relationships, "Relationship")
        rel.set("Id", rid)
        rel.set("Type", f"http://schemas.openxmlformats.org/officeDocument/2006/relationships/{rtype}")
        rel.set("Target", target)
    return tostring(relationships, encoding="unicode")

def create_content_types_xml(slide_count):
    """Create [Content_Types].xml"""
    types = Element("Types")
    types.set("xmlns", CONTENT_TYPES)

    defaults = [
        ("rels", "application/vnd.openxmlformats-package.relationships+xml"),
        ("xml", "application/xml"),
    ]
    for ext, ct in defaults:
        d = SubElement(types, "Default")
        d.set("Extension", ext)
        d.set("ContentType", ct)

    overrides = [
        ("/ppt/presentation.xml", "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"),
        ("/ppt/slideMasters/slideMaster1.xml", "application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"),
        ("/ppt/slideLayouts/slideLayout1.xml", "application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"),
    ]
    for part, ct in overrides:
        o = SubElement(types, "Override")
        o.set("PartName", part)
        o.set("ContentType", ct)

    for i in range(1, slide_count + 1):
        o = SubElement(types, "Override")
        o.set("PartName", f"/ppt/slides/slide{i}.xml")
        o.set("ContentType", "application/vnd.openxmlformats-officedocument.presentationml.slide+xml")

    return tostring(types, encoding="unicode")

# =============== Generate all slides ===============

def gen_slides():
    """Generate all slide XML content"""
    slides = []

    # ---- Slide 1: 封面 ----
    shapes1 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 7.5, "preset": "rect", "fill": BG_DARK, "name": "bg"},
        {"x": 0.5, "y": 0.2, "w": 12, "h": 0.4, "preset": "rect", "fill": ACCENT, "name": "accent_line",
         "text": "西南石油大学  |  Southwest Petroleum University", "fontSize": 12, "color": GRAY, "bold": False},
        {"x": 0.8, "y": 1.8, "w": 11.5, "h": 0.8, "preset": "rect", "fill": "none",
         "text": "大模型新技术在软件开发中的应用", "fontSize": 42, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 2.7, "w": 11.5, "h": 0.6, "preset": "rect", "fill": "none",
         "text": "基于 Claude Code 的智能双语个人作品集网站开发实践", "fontSize": 22, "color": ACCENT, "bold": False},
        {"x": 0.8, "y": 3.5, "w": 3, "h": 0.04, "preset": "rect", "fill": ACCENT},
        {"x": 0.8, "y": 4.0, "w": 6, "h": 2.0, "preset": "rect", "fill": "none",
         "text": "答辩人：_______\n学  号：_______\n专  业：_______\n指导教师：_______", "fontSize": 16, "color": "F5F5F5", "bold": False},
        {"x": 0.8, "y": 6.5, "w": 3, "h": 0.4, "preset": "rect", "fill": "none",
         "text": "2026年5月", "fontSize": 14, "color": GRAY, "bold": False},
        {"x": 0.5, "y": 0.3, "w": 0.9, "h": 0.9, "preset": "rect", "fill": "none",
         "text": "🏛", "fontSize": 36, "color": WHITE, "bold": False},
        {"x": 9.5, "y": 3.0, "w": 3.5, "h": 2.5, "preset": "rect", "fill": "none",
         "text": "⚡ Next.js 14\n🎨 Tailwind CSS\n🌐 中英双语\n🔐 JWT 认证\n🤖 AI 驱动开发", "fontSize": 13, "color": GRAY, "bold": False},
    ]
    slides.append(("slide1", create_slide_xml(shapes1, BG_DARK)))

    # ---- Slide 2: 目录 ----
    toc_text = "01  项目背景与动机\n     为什么选择大模型辅助开发？\n\n02  技术栈与大模型工具\n     使用的核心技术一览\n\n03  大模型驱动的开发过程\n     AI 如何参与软件开发的各个阶段\n\n04  系统架构设计\n     前端架构、数据流与API设计\n\n05  核心功能展示\n     中英双语切换、管理面板等亮点\n\n06  技术难点与解决方案\n     开发中遇到的关键问题及AI辅助修复\n\n07  成果演示与视频展示\n     网站效果截图与演示视频录制指南\n\n08  总结与展望\n     对大模型应用的认识与未来方向"

    shapes2 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "  汇报目录", "fontSize": 30, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 1.3, "w": 11.5, "h": 5.8, "preset": "rect", "fill": "none",
         "text": toc_text, "fontSize": 14, "color": WHITE, "bold": False},
    ]
    slides.append(("slide2", create_slide_xml(shapes2, BG_DARK)))

    # ---- Slide 3: 项目背景与动机 ----
    shapes3 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "01  项目背景与动机", "fontSize": 30, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 1.4, "w": 5.5, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "大模型时代的软件开发变革", "fontSize": 20, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 2.0, "w": 5.5, "h": 4.0, "preset": "rect", "fill": "none",
         "text": (
             "以ChatGPT、Claude为代表的大语言模型正在\n"
             "深刻改变软件开发方式。AI编程助手从简单的\n"
             "代码补全进化到完整的项目协作伙伴。\n\n"
             "选题意义：\n"
             "  • 避免粗浅应用（如PPT制作、简单文案生成）\n"
             "  • 展示大模型在复杂全栈项目中的实际开发能力\n"
             "  • 探索人机协作编程的最佳实践\n"
             "  • 传统开发 vs AI辅助：效率提升3-5倍"
         ), "fontSize": 13, "color": "F5F5F5", "bold": False},
        # Right cards
        {"x": 7.0, "y": 1.4, "w": 5.5, "h": 1.3, "preset": "rect", "fill": "1A1A1A",
         "text": "避免的粗浅应用\n\n使用大模型制作PPT、写文案\n简单问答式交互\n单次代码生成无迭代", "fontSize": 11, "color": GRAY, "bold": False},
        {"x": 7.0, "y": 3.0, "w": 5.5, "h": 1.5, "preset": "rect", "fill": "1A1A1A",
         "text": "本项目的复杂性\n\n全栈项目：前端+后端+数据库+认证\n多轮迭代：需求分析→架构设计→编码→调试\n人机协作：AI负责实现，人负责决策与审查", "fontSize": 11, "color": GRAY, "bold": False},
        {"x": 7.0, "y": 4.8, "w": 5.5, "h": 1.2, "preset": "rect", "fill": "1A1A1A",
         "text": "核心创新点\n\n中英双语内容管理（非简单翻译）\n在线可视化编辑面板\nAI辅助的全流程开发实践", "fontSize": 11, "color": GRAY, "bold": False},
    ]
    slides.append(("slide3", create_slide_xml(shapes3, BG_DARK)))

    # ---- Slide 4: 技术栈 ----
    shapes4 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "02  技术栈与大模型工具", "fontSize": 30, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 1.3, "w": 5.5, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "大模型 / AI 工具", "fontSize": 18, "color": ACCENT, "bold": True},
        {"x": 0.8, "y": 1.8, "w": 5.5, "h": 4.5, "preset": "rect", "fill": "none",
         "text": (
             "Claude Code (Anthropic)\n"
             "核心开发工具，代码生成、架构设计、调试修复\n\n"
             "Claude Agent SDK\n"
             "多智能体协作，并行处理复杂任务\n\n"
             "DeepSeek-V4\n"
             "底层大语言模型，代码理解与生成能力\n\n"
             "AI 驱动的工作流\n"
             "需求→计划→探索→编码→测试→修复\n"
             "全流程AI辅助"
         ), "fontSize": 12, "color": "F5F5F5", "bold": False},
        {"x": 7.0, "y": 1.3, "w": 5.5, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "项目技术栈", "fontSize": 18, "color": "22C55E", "bold": True},
        {"x": 7.0, "y": 1.8, "w": 5.5, "h": 4.5, "preset": "rect", "fill": "none",
         "text": (
             "前端框架：Next.js 14 (App Router), React 18, TypeScript\n"
             "样式方案：Tailwind CSS, CSS Variables 主题系统\n"
             "动画库：Framer Motion (滚动动画、视差效果)\n"
             "数据存储：JSON 文件存储 + Supabase (可选切换)\n"
             "认证方案：JWT (基于 jose 库), HttpOnly Cookie\n"
             "图片处理：Sharp 服务端压缩, react-dropzone 拖拽\n"
             "富文本：react-markdown 渲染\n"
             "部署平台：Vercel 一键部署"
         ), "fontSize": 11, "color": "F5F5F5", "bold": False},
    ]
    slides.append(("slide4", create_slide_xml(shapes4, BG_DARK)))

    # ---- Slide 5: 开发过程 ----
    phases = [
        ("Phase 1\n需求分析", "📋", "向Claude Code描述完整项目需求\nAI生成详细的实施计划和架构方案"),
        ("Phase 2\n架构设计", "🏗", "Claude分析需求后输出\n目录结构、数据流设计、技术选型"),
        ("Phase 3\n代码实现", "💻", "Claude逐文件生成代码\n组件、API路由、工具库\n并行创建多个模块"),
        ("Phase 4\n调试修复", "🔧", "遇到编译错误、类型错误\nAI自主分析错误链\n定位根因并修复"),
        ("Phase 5\n迭代优化", "🔄", "提出新需求（如中英双语）\nAI探索代码库→设计→实施\n多轮迭代完善功能"),
    ]

    shapes5 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "03  大模型驱动的开发过程", "fontSize": 30, "color": WHITE, "bold": True},
    ]

    for i, (title, icon, desc) in enumerate(phases):
        x = 0.3 + i * 2.55
        shapes5.append({"x": x, "y": 1.5, "w": 2.4, "h": 4.5, "preset": "rect", "fill": "1A1A2A"})
        shapes5.append({"x": x + 0.1, "y": 1.7, "w": 2.2, "h": 0.4, "preset": "rect", "fill": "none",
                        "text": title, "fontSize": 11, "color": ACCENT, "bold": True})
        shapes5.append({"x": x + 0.1, "y": 2.3, "w": 2.2, "h": 0.6, "preset": "rect", "fill": "none",
                        "text": icon, "fontSize": 30, "color": WHITE, "bold": False})
        shapes5.append({"x": x + 0.1, "y": 3.0, "w": 2.2, "h": 2.5, "preset": "rect", "fill": "none",
                        "text": desc, "fontSize": 10, "color": GRAY, "bold": False})

    shapes5.append({"x": 0.8, "y": 6.5, "w": 11.5, "h": 0.5, "preset": "rect", "fill": "none",
                    "text": "关键洞察：AI不是替代开发者，而是将开发者从重复劳动中解放出来，让开发者专注于架构决策、创意设计和质量把控。",
                    "fontSize": 12, "color": "D4A01F", "bold": False})
    slides.append(("slide5", create_slide_xml(shapes5, BG_DARK)))

    # ---- Slide 6: 架构设计 ----
    shapes6 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "04  系统架构设计", "fontSize": 30, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 1.3, "w": 11, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "分层架构与数据流", "fontSize": 20, "color": WHITE, "bold": True},
    ]

    layers = [
        ("表现层 Presentation", ACCENT,
         "React 组件 (Header/Skills/Experience/Projects/Contact)\n"
         "Framer Motion 动画 (FadeIn / 视差滚动)\n"
         "ThemeProvider (暗色/亮色) + LanguageProvider (中/英)"),
        ("数据层 Data Layer", "22C55E",
         "ResumeData 接口 → 统一数据结构\n"
         "Storage Adapter → 本地JSON / Supabase 可切换\n"
         "LocalizedString → 双语字段自动解析"),
        ("API 层 API Routes", "D4A01F",
         "GET /api/resume → 公开读取\n"
         "PUT /api/resume → JWT认证后写入\n"
         "POST /api/auth → 密码验证+会话创建\n"
         "POST /api/upload → 图片上传+Sharp压缩"),
        ("存储层 Storage", "EF4444",
         "data/resume.json → 默认本地JSON存储\n"
         "Supabase → 可选云数据库\n"
         "public/uploads/ → 本地图片存储\n"
         "Cloudinary → 可选云图片存储"),
    ]

    for i, (title, color, desc) in enumerate(layers):
        y = 2.0 + i * 1.3
        shapes6.append({"x": 0.8, "y": y, "w": 11.5, "h": 1.15, "preset": "rect", "fill": "1A1A2A"})
        shapes6.append({"x": 0.8, "y": y, "w": 0.06, "h": 1.15, "preset": "rect", "fill": color})
        shapes6.append({"x": 1.1, "y": y + 0.05, "w": 10.5, "h": 0.3, "preset": "rect", "fill": "none",
                        "text": title, "fontSize": 14, "color": color, "bold": True})
        shapes6.append({"x": 1.1, "y": y + 0.4, "w": 10.5, "h": 0.7, "preset": "rect", "fill": "none",
                        "text": desc, "fontSize": 10, "color": "F5F5F5", "bold": False})

    shapes6.append({"x": 0.8, "y": 7.0, "w": 11, "h": 0.3, "preset": "rect", "fill": "none",
                    "text": "数据流：data/resume.json → readResume() → page.tsx(服务端) → ResumeView(客户端) → 各展示组件",
                    "fontSize": 10, "color": GRAY, "bold": False})
    slides.append(("slide6", create_slide_xml(shapes6, BG_DARK)))

    # ---- Slide 7: 核心功能展示 ----
    shapes7 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "05  核心功能展示 — 公共页面", "fontSize": 30, "color": WHITE, "bold": True},
    ]

    features = [
        ("中英双语切换", "自主设计的LocalizedString数据结构\n每个文本字段存储{zh, en}双值\n语言选择持久化到localStorage\nUI标签与数据内容同步切换"),
        ("暗色/亮色主题", "基于next-themes实现\n跟随系统偏好自动切换\nCSS Variables驱动\n所有组件无缝适配"),
        ("Framer Motion动画", "滚动触发淡入动画(FadeIn)\n视差滚动效果\n技能标签交错入场\n项目卡片展开/收起"),
        ("全响应式设计", "移动端→平板→桌面端\nTailwind CSS断点系统\n触摸友好的交互元素\n图片自适应优化"),
    ]

    for i, (title, desc) in enumerate(features):
        col = i % 2
        row = i // 2
        x = 0.4 + col * 6.3
        y = 1.4 + row * 2.7
        shapes7.append({"x": x, "y": y, "w": 6.0, "h": 2.4, "preset": "rect", "fill": "1A1A2A"})
        shapes7.append({"x": x + 0.2, "y": y + 0.1, "w": 5.6, "h": 0.3, "preset": "rect", "fill": "none",
                        "text": title, "fontSize": 16, "color": WHITE, "bold": True})
        shapes7.append({"x": x + 0.2, "y": y + 0.5, "w": 5.6, "h": 1.8, "preset": "rect", "fill": "none",
                        "text": desc, "fontSize": 11, "color": "F5F5F5", "bold": False})

    shapes7.append({"x": 0.4, "y": 6.5, "w": 12.5, "h": 0.5, "preset": "rect", "fill": "2A2A3A",
                    "text": "  [此处放公共页面完整截图 - 暗色模式+英文界面]",
                    "fontSize": 10, "color": GRAY, "bold": False})
    slides.append(("slide7", create_slide_xml(shapes7, BG_DARK)))

    # ---- Slide 8: 管理面板 ----
    shapes8 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "05  核心功能展示 — 管理面板与双语编辑", "fontSize": 30, "color": WHITE, "bold": True},
    ]

    admin_features = [
        ("JWT 安全认证", "密码验证后签发JWT Token\nHttpOnly Cookie防XSS攻击\nAPI路由自动验证会话\n会话过期自动退出"),
        ("可视化在线编辑", "所有内容在线编辑无需改代码\n基本信息/技能/经历/项目/联系方式\n实时保存到服务器JSON文件\n刷新即生效"),
        ("中英双语内容管理", "每个编辑区配备中文|EN切换标签\n同一字段两种语言独立编辑\n自动处理旧数据兼容\n保存后公共页面立即支持切换"),
        ("图片上传与压缩", "react-dropzone拖拽上传\nSharp服务端自动压缩\n支持管理面板直接预览\n本地存储+Cloudinary可选"),
    ]

    for i, (title, desc) in enumerate(admin_features):
        col = i % 2
        row = i // 2
        x = 0.4 + col * 6.3
        y = 1.4 + row * 2.7
        shapes8.append({"x": x, "y": y, "w": 6.0, "h": 2.4, "preset": "rect", "fill": "1A1A2A"})
        shapes8.append({"x": x + 0.2, "y": y + 0.1, "w": 5.6, "h": 0.3, "preset": "rect", "fill": "none",
                        "text": title, "fontSize": 16, "color": WHITE, "bold": True})
        shapes8.append({"x": x + 0.2, "y": y + 0.5, "w": 5.6, "h": 1.8, "preset": "rect", "fill": "none",
                        "text": desc, "fontSize": 11, "color": "F5F5F5", "bold": False})

    shapes8.append({"x": 0.4, "y": 6.5, "w": 6.0, "h": 0.5, "preset": "rect", "fill": "2A2A3A",
                    "text": "  [此处放管理面板截图 - 编辑中文字段]",
                    "fontSize": 10, "color": GRAY, "bold": False})
    shapes8.append({"x": 6.8, "y": 6.5, "w": 6.0, "h": 0.5, "preset": "rect", "fill": "2A2A3A",
                    "text": "  [此处放公共页面中文模式截图]",
                    "fontSize": 10, "color": GRAY, "bold": False})
    slides.append(("slide8", create_slide_xml(shapes8, BG_DARK)))

    # ---- Slide 9: 技术难点与AI辅助解决 ----
    shapes9 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "06  技术难点与 AI 辅助解决方案", "fontSize": 30, "color": WHITE, "bold": True},
        # Table header
        {"x": 0.5, "y": 1.3, "w": 3.8, "h": 0.45, "preset": "rect", "fill": ACCENT,
         "text": "  问  题", "fontSize": 14, "color": WHITE, "bold": True},
        {"x": 4.5, "y": 1.3, "w": 4.0, "h": 0.45, "preset": "rect", "fill": ACCENT,
         "text": "  AI 解决方案", "fontSize": 14, "color": WHITE, "bold": True},
        {"x": 8.7, "y": 1.3, "w": 4.1, "h": 0.45, "preset": "rect", "fill": ACCENT,
         "text": "  结  果", "fontSize": 14, "color": WHITE, "bold": True},
    ]

    problems = [
        ("Supabase模块在Webpack中\n静态解析导致构建失败",
         "将Supabase函数抽取到独立文件\n使用动态 import() 延迟加载\n在 storage.ts 中按条件导入",
         "构建通过\n本地模式不依赖Supabase"),
        ("checkAuth用PUT发送空{}\n意外覆写resume.json",
         "Claude分析错误链：空body→\nJSON.parse('{}')→覆写文件\n新增 GET /api/auth 安全检测",
         "数据安全\n不再误写数据"),
        ("Education和Experience\n字段名不同但共用编辑器",
         "重构为泛型编辑器：接受fields\n配置{org, role, hasCurrent}\n动态决定字段映射",
         "一组代码\n处理两种数据类型"),
        ("客户端组件导入fs/sharp\n等Node.js模块",
         "抽取shared类型到localized.ts\n客户端从localized.ts导入\n服务端代码保持在resume.ts",
         "编译通过\n客户端/服务端分离"),
        ("中英双语TypeScript类型\n迁移与向后兼容",
         "定义LocalizedString类型\nresolveLocalized()同时接受\nstring | LocalizedString",
         "旧数据无缝兼容\n编辑时自动迁移"),
    ]

    for i, (prob, solution, result) in enumerate(problems):
        y = 1.85 + i * 1.05
        bg = "1A1A2A" if i % 2 == 0 else "151525"
        shapes9.append({"x": 0.5, "y": y, "w": 12.3, "h": 0.95, "preset": "rect", "fill": bg})
        shapes9.append({"x": 0.7, "y": y + 0.05, "w": 3.5, "h": 0.85, "preset": "rect", "fill": "none",
                        "text": prob, "fontSize": 9, "color": "F5F5F5", "bold": False})
        shapes9.append({"x": 4.7, "y": y + 0.05, "w": 3.6, "h": 0.85, "preset": "rect", "fill": "none",
                        "text": solution, "fontSize": 9, "color": "F5F5F5", "bold": False})
        shapes9.append({"x": 8.9, "y": y + 0.05, "w": 3.7, "h": 0.85, "preset": "rect", "fill": "none",
                        "text": result, "fontSize": 9, "color": "22C55E", "bold": True})
    slides.append(("slide9", create_slide_xml(shapes9, BG_DARK)))

    # ---- Slide 10: 成果展示 ----
    shapes10 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "07  成果展示 — 网站效果截图（请替换为实际截图）", "fontSize": 28, "color": WHITE, "bold": True},
    ]

    screenshots = [
        "公共页面 - 英文暗色模式\n展示完整简历页面\nHeader + Skills + Experience\n+ Education + Projects + Contact\n\n[ 此处插入截图 ]",
        "公共页面 - 中文亮色模式\n语言切换后的中文界面\n所有内容切换为中文\nUI标签同步切换\n\n[ 此处插入截图 ]",
        "管理面板 - 登录界面\n密码输入→JWT认证\n进入在线编辑面板\n\n[ 此处插入截图 ]",
        "管理面板 - 编辑中文字段\n基本信息编辑器\n语言切换标签选中'中文'\n实时编辑中文内容\n\n[ 此处插入截图 ]",
        "管理面板 - 项目编辑\n项目卡片编辑器\n图片上传+Markdown描述\n标签管理\n\n[ 此处插入截图 ]",
        "移动端响应式展示\n手机/平板上的显示效果\n自适应布局\n触摸友好的交互\n\n[ 此处插入截图 ]",
    ]

    for i, desc in enumerate(screenshots):
        col = i % 3
        row = i // 3
        x = 0.3 + col * 4.3
        y = 1.3 + row * 2.9
        shapes10.append({"x": x, "y": y, "w": 4.0, "h": 2.7, "preset": "rect", "fill": "2A2A3A"})
        shapes10.append({"x": x + 0.15, "y": y + 0.1, "w": 3.7, "h": 2.5, "preset": "rect", "fill": "none",
                         "text": desc, "fontSize": 10, "color": GRAY, "bold": False})
    slides.append(("slide10", create_slide_xml(shapes10, BG_DARK)))

    # ---- Slide 11: 视频录制指南 ----
    shapes11 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "07  视频演示录制指南（建议时长 8-10 分钟）", "fontSize": 28, "color": WHITE, "bold": True},
    ]

    video_script = [
        ("场景1 - 项目概览 (1分钟)",
         "打开浏览器访问网站首页，展示完整的作品集页面滚动浏览。\n"
         "指出Framer Motion滚动动画效果。介绍页面各区块：Header/Skills/Experience/Projects/Contact。\n"
         "旁白：'这是一个由大模型Claude Code辅助开发的全栈双语作品集网站'"),
        ("场景2 - 主题与语言切换 (1.5分钟)",
         "点击太阳/月亮图标切换暗色/亮色模式，指出所有组件无缝适配。\n"
         "点击语言切换按钮'中文/EN'，展示页面UI标签从英文变为中文。\n"
         "说明：'双语内容均由管理面板自主填写，非自动翻译'"),
        ("场景3 - 管理面板登录 (1分钟)",
         "在URL后加/admin进入管理页面，展示密码输入界面，输入密码并登录。\n"
         "说明JWT安全认证机制（HttpOnly Cookie防XSS）。"),
        ("场景4 - 在线编辑内容 (2分钟)",
         "展示管理面板全貌。切换到'中文'标签，编辑基本信息的中文内容。\n"
         "点击'保存所有更改'。返回公共页面刷新，展示中文内容已生效。\n"
         "说明：'所有数据存储为JSON，支持本地和云存储'"),
        ("场景5 - 技术亮点 (1.5分钟)",
         "展示项目目录结构（VS Code截图）。指出关键文件：resume.ts(数据模型)、\n"
         "LanguageProvider.tsx(语言切换)。展示代码片段：LocalizedString类型定义。\n"
         "说明：'AI参与了从架构设计到代码实现的全部环节'"),
        ("场景6 - 总结 (1分钟)",
         "总结大模型在开发中的作用。对比传统开发方式的效率提升。\n"
         "展望AI辅助编程的未来。"),
    ]

    for i, (title, content) in enumerate(video_script):
        y = 1.3 + i * 0.95
        shapes11.append({"x": 0.6, "y": y, "w": 12.0, "h": 0.85, "preset": "rect", "fill": "1A1A2A"})
        shapes11.append({"x": 0.8, "y": y + 0.05, "w": 3.5, "h": 0.25, "preset": "rect", "fill": "none",
                         "text": title, "fontSize": 11, "color": ACCENT, "bold": True})
        shapes11.append({"x": 0.8, "y": y + 0.3, "w": 11.5, "h": 0.5, "preset": "rect", "fill": "none",
                         "text": content, "fontSize": 8, "color": "F5F5F5", "bold": False})

    shapes11.append({"x": 0.6, "y": 7.0, "w": 12.0, "h": 0.35, "preset": "rect", "fill": "442A2A",
                     "text": "  [此处可嵌入最终演示视频或视频封面图]",
                     "fontSize": 10, "color": "EF4444", "bold": False})
    slides.append(("slide11", create_slide_xml(shapes11, BG_DARK)))

    # ---- Slide 12: 总结与展望 ----
    shapes12 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 1.0, "preset": "rect", "fill": BG_DARK,
         "text": "08  总结与展望", "fontSize": 30, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 1.3, "w": 5.5, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "项目总结", "fontSize": 20, "color": WHITE, "bold": True},
        {"x": 0.8, "y": 1.9, "w": 5.5, "h": 4.5, "preset": "rect", "fill": "none",
         "text": (
             "成功构建功能完整的全栈双语作品集网站\n"
             "包含16个组件、4条API路由、完整认证系统\n"
             "支持中英双语独立编辑、主题切换、响应式布局\n"
             "大模型Claude Code参与了需求分析→架构设计→\n"
             "编码实现→调试修复→迭代优化的全流程\n"
             "累计编写代码文件30+个，零行手写代码\n"
             "开发周期大幅缩短（传统3-5天→AI辅助6-8小时）\n\n"
             "人机分工：\n"
             "AI负责：代码实现、类型检查、错误修复、文件创建\n"
             "人负责：需求决策、架构审查、质量把关、创意设计\n"
             "关键：人始终在决策循环中（Human-in-the-Loop）"
         ), "fontSize": 11, "color": "F5F5F5", "bold": False},
        {"x": 7.0, "y": 1.3, "w": 5.5, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "对大模型应用的认识与展望", "fontSize": 16, "color": "D4A01F", "bold": True},
        {"x": 7.0, "y": 1.9, "w": 5.5, "h": 4.5, "preset": "rect", "fill": "none",
         "text": (
             "对大模型软件开发的认识：\n"
             "大模型已能胜任90%的编码工作\n"
             "关键在于准确的提示工程(Prompt Engineering)\n"
             "开发者角色从'编码者'转向'架构师+审核者'\n"
             "复杂项目需要多轮迭代而非一次性生成\n\n"
             "未来方向：\n"
             "探索AI Agent多智能体协作开发\n"
             "大模型驱动的自动化测试与CI/CD集成\n"
             "AI辅助的代码审查与安全审计\n"
             "低代码/无代码平台的AI赋能\n\n"
             "个人感悟：\n"
             "掌握AI工具是未来工程师的核心竞争力\n"
             "理解原理 > 背诵API（大模型补足了后者）\n"
             "创造力、判断力、沟通能力更加重要"
         ), "fontSize": 11, "color": "F5F5F5", "bold": False},
    ]
    slides.append(("slide12", create_slide_xml(shapes12, BG_DARK)))

    # ---- Slide 13: 致谢 ----
    shapes13 = [
        {"x": 0, "y": 0, "w": 13.333, "h": 7.5, "preset": "rect", "fill": BG_DARK},
        {"x": 0, "y": 0, "w": 13.333, "h": 0.06, "preset": "rect", "fill": ACCENT},
        {"x": 0.8, "y": 2.3, "w": 11.5, "h": 1.0, "preset": "rect", "fill": "none",
         "text": "感谢聆听", "fontSize": 50, "color": WHITE, "bold": True, "align": "ctr"},
        {"x": 0.8, "y": 3.3, "w": 11.5, "h": 0.5, "preset": "rect", "fill": "none",
         "text": "Thank You for Listening", "fontSize": 26, "color": GRAY, "bold": False, "align": "ctr"},
        {"x": 5.5, "y": 3.9, "w": 2.3, "h": 0.04, "preset": "rect", "fill": ACCENT},
        {"x": 0.8, "y": 4.5, "w": 11.5, "h": 0.4, "preset": "rect", "fill": "none",
         "text": "基于 Claude Code 的智能双语作品集网站开发实践", "fontSize": 16, "color": GRAY, "bold": False, "align": "ctr"},
        {"x": 0.8, "y": 5.1, "w": 11.5, "h": 0.4, "preset": "rect", "fill": "none",
         "text": "西南石油大学  |  Southwest Petroleum University", "fontSize": 14, "color": GRAY, "bold": False, "align": "ctr"},
        {"x": 5.9, "y": 5.8, "w": 1.5, "h": 1.0, "preset": "rect", "fill": "none",
         "text": "🏛", "fontSize": 48, "color": ACCENT, "bold": False, "align": "ctr"},
        {"x": 0.8, "y": 6.5, "w": 11.5, "h": 0.3, "preset": "rect", "fill": "none",
         "text": "联系方式：_______  |  指导教师：_______", "fontSize": 12, "color": GRAY, "bold": False, "align": "ctr"},
    ]
    slides.append(("slide13", create_slide_xml(shapes13, BG_DARK)))

    return slides

# =============== Build PPTX Package ===============

def build_pptx(output_path):
    slides = gen_slides()
    slide_count = len(slides)

    # Create in-memory zip
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zf:
        # [Content_Types].xml
        zf.writestr('[Content_Types].xml', create_content_types_xml(slide_count))

        # _rels/.rels
        zf.writestr('_rels/.rels', create_rels_xml([
            ("rId1", "officeDocument", "ppt/presentation.xml"),
        ]))

        # ppt/_rels/presentation.xml.rels
        slide_rels = [("rId1", "slideMaster", "slideMasters/slideMaster1.xml")]
        for i in range(1, slide_count + 1):
            slide_rels.append((f"rId{i + 1}", "slide", f"slides/slide{i}.xml"))
        zf.writestr('ppt/_rels/presentation.xml.rels', create_rels_xml(slide_rels))

        # ppt/presentation.xml
        zf.writestr('ppt/presentation.xml', create_presentation_xml(slide_count))

        # ppt/slideMasters/slideMaster1.xml
        zf.writestr('ppt/slideMasters/slideMaster1.xml', create_slide_master_xml())

        # ppt/slideMasters/_rels/slideMaster1.xml.rels
        zf.writestr('ppt/slideMasters/_rels/slideMaster1.xml.rels', create_rels_xml([
            ("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"),
        ]))

        # ppt/slideLayouts/slideLayout1.xml
        zf.writestr('ppt/slideLayouts/slideLayout1.xml', create_slide_layout_xml())

        # ppt/slideLayouts/_rels/slideLayout1.xml.rels (minimal)
        zf.writestr('ppt/slideLayouts/_rels/slideLayout1.xml.rels', create_rels_xml([]))

        # Slides
        for i, (name, xml) in enumerate(slides):
            zf.writestr(f'ppt/slides/slide{i + 1}.xml', xml)
            # Each slide gets a rels file
            zf.writestr(f'ppt/slides/_rels/slide{i + 1}.xml.rels', create_rels_xml([]))

    with open(output_path, 'wb') as f:
        f.write(buf.getvalue())

    print(f"PPT saved: {output_path}")
    print(f"Slides: {slide_count}")

if __name__ == "__main__":
    build_pptx("大模型新技术应用-智能双语作品集网站开发.pptx")
