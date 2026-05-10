"""
Generate a PPT presentation about using Large Language Models (Claude Code)
to build a bilingual portfolio website.
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ------- Color Palette -------
INDIGO = RGBColor(0x4F, 0x46, 0xE5)
DARK_BG = RGBColor(0x0A, 0x0A, 0x0A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xF5, 0xF5, 0xF5)
MUTED = RGBColor(0x73, 0x73, 0x73)
ACCENT_LIGHT = RGBColor(0xEE, 0xF2, 0xFF)
BLUE_DARK = RGBColor(0x1E, 0x3A, 0x5F)  # SWPU blue
GOLD = RGBColor(0xD4, 0xA0, 0x1F)

prs = Presentation()
prs.slide_width = Inches(13.333)  # 16:9 widescreen
prs.slide_height = Inches(7.5)

# ------- Helper Functions -------

def add_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, width, height, color, alpha=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18, color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Microsoft YaHei"):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_title_bar(slide, title_text):
    """Add a dark top bar with title"""
    add_rect(slide, Inches(0), Inches(0), prs.slide_width, Inches(1.1), DARK_BG)
    add_text_box(slide, Inches(0.8), Inches(0.2), Inches(11), Inches(0.7),
                 title_text, font_size=32, color=WHITE, bold=True)

def add_page_number(slide, num):
    add_text_box(slide, Inches(12.3), Inches(7.0), Inches(0.8), Inches(0.4),
                 str(num), font_size=10, color=MUTED, alignment=PP_ALIGN.RIGHT)

def add_subtitle_text(slide, left, top, width, height, items, font_size=16, color=WHITE):
    """Add a list of text items"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.font.name = "Microsoft YaHei"
        p.space_after = Pt(8)
    return txBox

def add_card(slide, left, top, width, height, title, content, title_color=INDIGO):
    """Add a card-style box"""
    shape = add_rect(slide, left, top, width, height, RGBColor(0x1A, 0x1A, 0x1A))
    shape.shadow.inherit = False
    add_text_box(slide, left + Inches(0.2), top + Inches(0.1), width - Inches(0.4), Inches(0.4),
                 title, font_size=14, color=title_color, bold=True)
    add_text_box(slide, left + Inches(0.2), top + Inches(0.5), width - Inches(0.4), height - Inches(0.6),
                 content, font_size=11, color=MUTED)

def add_icon_bullet(slide, left, top, icon, text, font_size=14, text_color=WHITE):
    """Add an icon + text bullet"""
    add_text_box(slide, left, top, Inches(0.5), Inches(0.4),
                 icon, font_size=font_size, color=INDIGO, bold=True)
    add_text_box(slide, left + Inches(0.5), top, Inches(9), Inches(0.4),
                 text, font_size=font_size, color=text_color)

# ============================================================
# SLIDE 1: 封面
# ============================================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # blank
add_bg(slide1, DARK_BG)

# Decorative top accent line
add_rect(slide1, Inches(0), Inches(0), prs.slide_width, Inches(0.06), INDIGO)

# SWPU Logo
logo_path = "public/uploads/swpu-baike.jpg"
if os.path.exists(logo_path):
    slide1.shapes.add_picture(logo_path, Inches(0.5), Inches(0.3), Inches(0.9), Inches(0.9))

# University name
add_text_box(slide1, Inches(1.6), Inches(0.45), Inches(6), Inches(0.4),
             "西南石油大学  |  Southwest Petroleum University",
             font_size=13, color=MUTED)

# Main title
add_text_box(slide1, Inches(0.8), Inches(1.8), Inches(11.5), Inches(1.0),
             "大模型新技术在软件开发中的应用",
             font_size=42, color=WHITE, bold=True)

# Subtitle
add_text_box(slide1, Inches(0.8), Inches(2.9), Inches(11.5), Inches(0.8),
             "基于 Claude Code 的智能双语个人作品集网站开发实践",
             font_size=24, color=INDIGO)

# Divider line
add_rect(slide1, Inches(0.8), Inches(3.8), Inches(3), Inches(0.04), INDIGO)

# Info section
info_items = [
    "答辩人：_______",
    "学  号：_______",
    "专  业：_______",
    "指导教师：_______",
]
add_subtitle_text(slide1, Inches(0.8), Inches(4.2), Inches(5), Inches(2.5),
                  info_items, font_size=16, color=LIGHT_GRAY)

# Date
add_text_box(slide1, Inches(0.8), Inches(6.6), Inches(5), Inches(0.4),
             "2026年5月", font_size=14, color=MUTED)

# Right side decorative elements
add_rect(slide1, Inches(9.5), Inches(2.0), Inches(3.5), Inches(0.015), INDIGO)
add_rect(slide1, Inches(10.5), Inches(2.3), Inches(2.5), Inches(0.015), INDIGO)

# Key tech tags on right
tags = ["⚡ Next.js 14", "🎨 Tailwind CSS", "🌐 中英双语", "🔐 JWT 认证", "🤖 AI 驱动开发"]
for i, tag in enumerate(tags):
    add_text_box(slide1, Inches(9.5), Inches(3.0 + i * 0.55), Inches(3.5), Inches(0.4),
                 tag, font_size=13, color=MUTED)

print("Slide 1 done")

# ============================================================
# SLIDE 2: 目录
# ============================================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide2, DARK_BG)
add_title_bar(slide2, "汇报目录")
add_page_number(slide2, 2)

toc_items = [
    ("01", "项目背景与动机", "为什么选择大模型辅助开发？"),
    ("02", "技术栈与大模型工具", "使用的核心技术一览"),
    ("03", "大模型驱动的开发过程", "AI 如何参与软件开发的各个阶段"),
    ("04", "系统架构设计", "前端架构、数据流与API设计"),
    ("05", "核心功能展示", "中英双语切换、管理面板等亮点"),
    ("06", "技术难点与解决方案", "开发中遇到的关键问题及AI辅助修复"),
    ("07", "成果演示与视频展示", "网站效果截图与演示视频录制指南"),
    ("08", "总结与展望", "对大模型应用的认识与未来方向"),
]

for i, (num, title, desc) in enumerate(toc_items):
    y = Inches(1.6 + i * 0.7)
    # Number
    add_text_box(slide2, Inches(1.0), y, Inches(0.8), Inches(0.5),
                 num, font_size=28, color=INDIGO, bold=True)
    # Title
    add_text_box(slide2, Inches(2.0), y, Inches(5), Inches(0.35),
                 title, font_size=18, color=WHITE, bold=True)
    # Desc
    add_text_box(slide2, Inches(2.0), y + Inches(0.32), Inches(5), Inches(0.3),
                 desc, font_size=11, color=MUTED)
    # Separator
    if i < len(toc_items) - 1:
        add_rect(slide2, Inches(2.0), y + Inches(0.62), Inches(10), Inches(0.005),
                 RGBColor(0x33, 0x33, 0x33))

print("Slide 2 done")

# ============================================================
# SLIDE 3: 项目背景与动机
# ============================================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide3, DARK_BG)
add_title_bar(slide3, "01  项目背景与动机")
add_page_number(slide3, 3)

# Left panel
add_text_box(slide3, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.5),
             "大模型时代的软件开发变革", font_size=22, color=WHITE, bold=True)

bg_items = [
    "• 以 ChatGPT、Claude 为代表的大语言模型正在深刻改变软件开发方式",
    "• 大模型不仅能生成代码片段，更能理解项目架构、进行全栈开发",
    "• AI 编程助手从简单的代码补全进化到完整的项目协作伙伴",
    "• 传统开发 vs AI辅助开发：效率提升 3-5 倍",
    "",
    "选题意义：",
    "• 避免粗浅应用（如PPT制作、简单文案生成）",
    "• 展示大模型在复杂全栈项目中的实际开发能力",
    "• 探索人机协作编程的最佳实践",
]
add_subtitle_text(slide3, Inches(0.8), Inches(2.2), Inches(5.5), Inches(4.8),
                  bg_items, font_size=13, color=LIGHT_GRAY)

# Right panel - cards
add_card(slide3, Inches(7.0), Inches(1.6), Inches(5.5), Inches(1.5),
         "❌ 避免的粗浅应用", "• 使用大模型制作PPT、写文案\n• 简单问答式交互\n• 单次代码生成无迭代",
         RGBColor(0xEF, 0x44, 0x44))

add_card(slide3, Inches(7.0), Inches(3.4), Inches(5.5), Inches(1.5),
         "✅ 本项目的复杂性", "• 全栈项目：前端+后端+数据库+认证\n• 多轮迭代：需求分析→架构设计→编码→调试→部署\n• 人机协作：AI负责实现，人负责决策与审查",
         RGBColor(0x22, 0xC5, 0x5E))

add_card(slide3, Inches(7.0), Inches(5.2), Inches(5.5), Inches(1.3),
         "🎯 核心创新点", "• 中英双语内容管理（非简单翻译）\n• 在线可视化编辑面板\n• AI辅助的全流程开发实践",
         GOLD)

print("Slide 3 done")

# ============================================================
# SLIDE 4: 技术栈与工具
# ============================================================
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide4, DARK_BG)
add_title_bar(slide4, "02  技术栈与大模型工具")
add_page_number(slide4, 4)

# Split into two columns
# LEFT: AI/大模型工具
add_text_box(slide4, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.5),
             "🤖 大模型 / AI 工具", font_size=20, color=INDIGO, bold=True)

ai_tools = [
    ("Claude Code (Anthropic)", "核心开发工具，负责代码生成、架构设计、调试修复"),
    ("Claude Agent SDK", "多智能体协作，并行处理复杂任务"),
    ("DeepSeek-V4", "底层大语言模型，提供代码理解与生成能力"),
    ("AI 驱动的工作流", "需求→计划→探索→编码→测试→修复 全流程AI辅助"),
]
for i, (name, desc) in enumerate(ai_tools):
    y = Inches(2.3 + i * 1.0)
    add_rect(slide4, Inches(0.8), y, Inches(5.7), Inches(0.8), RGBColor(0x1A, 0x1A, 0x2A))
    add_text_box(slide4, Inches(1.0), y + Inches(0.08), Inches(5.3), Inches(0.35),
                 name, font_size=14, color=WHITE, bold=True)
    add_text_box(slide4, Inches(1.0), y + Inches(0.42), Inches(5.3), Inches(0.3),
                 desc, font_size=11, color=MUTED)

# RIGHT: 技术栈
add_text_box(slide4, Inches(7.0), Inches(1.6), Inches(5.5), Inches(0.5),
             "🛠 项目技术栈", font_size=20, color=RGBColor(0x22, 0xC5, 0x5E), bold=True)

tech_items = [
    ("前端框架", "Next.js 14 (App Router), React 18, TypeScript"),
    ("样式方案", "Tailwind CSS, CSS Variables 主题系统"),
    ("动画库", "Framer Motion (滚动动画、视差效果)"),
    ("数据存储", "JSON文件存储 + Supabase (可选切换)"),
    ("认证", "JWT 基于 jose 库, HttpOnly Cookie"),
    ("图片处理", "Sharp 服务端压缩, react-dropzone 拖拽上传"),
    ("富文本", "react-markdown Markdown渲染"),
    ("部署", "Vercel 一键部署"),
]
for i, (name, desc) in enumerate(tech_items):
    y = Inches(2.3 + i * 0.6)
    add_text_box(slide4, Inches(7.0), y, Inches(2.0), Inches(0.35),
                 name, font_size=12, color=INDIGO, bold=True)
    add_text_box(slide4, Inches(9.0), y, Inches(3.8), Inches(0.35),
                 desc, font_size=11, color=LIGHT_GRAY)

print("Slide 4 done")

# ============================================================
# SLIDE 5: 开发过程
# ============================================================
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide5, DARK_BG)
add_title_bar(slide5, "03  大模型驱动的开发过程")
add_page_number(slide5, 5)

# Timeline / Process flow
steps = [
    ("Phase 1", "需求分析", "向Claude Code描述完整的\n项目需求，AI生成详细\n的实施计划", "📋"),
    ("Phase 2", "架构设计", "Claude分析需求后输出\n目录结构、数据流设计、\n技术选型方案", "🏗"),
    ("Phase 3", "代码实现", "Claude逐文件生成代码\n组件、API路由、工具库\n并行创建多个模块", "💻"),
    ("Phase 4", "调试修复", "遇到编译错误、类型错误\nAI自主分析错误链\n定位根因并修复", "🔧"),
    ("Phase 5", "迭代优化", "提出新需求（如中英双语）\nAI探索代码库→设计→实施\n多轮迭代完善功能", "🔄"),
]

for i, (phase, title, desc, icon) in enumerate(steps):
    x = Inches(0.5 + i * 2.5)
    # Card
    add_rect(slide5, x, Inches(1.6), Inches(2.3), Inches(4.8), RGBColor(0x1A, 0x1A, 0x2A))
    # Phase label
    add_text_box(slide5, x + Inches(0.15), Inches(1.75), Inches(2.0), Inches(0.3),
                 phase, font_size=10, color=INDIGO, bold=True)
    # Icon
    add_text_box(slide5, x + Inches(0.5), Inches(2.1), Inches(1.3), Inches(0.7),
                 icon, font_size=36, color=WHITE)
    # Title
    add_text_box(slide5, x + Inches(0.15), Inches(2.8), Inches(2.0), Inches(0.35),
                 title, font_size=16, color=WHITE, bold=True)
    # Description
    add_text_box(slide5, x + Inches(0.15), Inches(3.2), Inches(2.0), Inches(1.5),
                 desc, font_size=10, color=MUTED)
    # Arrow between cards
    if i < len(steps) - 1:
        add_text_box(slide5, x + Inches(2.3), Inches(3.8), Inches(0.3), Inches(0.3),
                     "→", font_size=18, color=INDIGO)

# Bottom insight
add_text_box(slide5, Inches(0.8), Inches(6.7), Inches(11), Inches(0.5),
             "💡 关键洞察：AI不是替代开发者，而是将开发者从重复劳动中解放出来，让开发者专注于架构决策、创意设计和质量把控。",
             font_size=12, color=GOLD)

print("Slide 5 done")

# ============================================================
# SLIDE 6: 系统架构设计
# ============================================================
slide6 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide6, DARK_BG)
add_title_bar(slide6, "04  系统架构设计")
add_page_number(slide6, 6)

# Architecture diagram (text-based)
add_text_box(slide6, Inches(0.8), Inches(1.5), Inches(11), Inches(0.5),
             "分层架构与数据流", font_size=20, color=WHITE, bold=True)

layers = [
    ("表现层 (Presentation)", "React 组件 → Header / Skills / Experience / Projects / Contact\nFramer Motion 动画 → FadeIn / 视差滚动\nThemeProvider → 暗色/亮色主题  |  LanguageProvider → 中/英切换", INDIGO),
    ("数据层 (Data Layer)", "ResumeData 接口 → 统一数据结构\nStorage Adapter → 本地JSON / Supabase 可切换\nLocalizedString → 双语字段自动解析", RGBColor(0x22, 0xC5, 0x5E)),
    ("API 层 (API Routes)", "GET /api/resume → 公开读取\nPUT /api/resume → JWT认证后写入\nPOST /api/auth → 密码验证+会话创建\nPOST /api/upload → 图片上传+Sharp压缩", GOLD),
    ("存储层 (Storage)", "data/resume.json → 默认本地JSON存储\nSupabase → 可选云数据库\npublic/uploads/ → 本地图片存储\nCloudinary → 可选云图片存储", RGBColor(0xEF, 0x44, 0x44)),
]

for i, (title, desc, color) in enumerate(layers):
    y = Inches(2.2 + i * 1.25)
    add_rect(slide6, Inches(0.8), y, Inches(11.5), Inches(1.1), RGBColor(0x1A, 0x1A, 0x2A))
    add_rect(slide6, Inches(0.8), y, Inches(0.06), Inches(1.1), color)
    add_text_box(slide6, Inches(1.1), y + Inches(0.08), Inches(10.5), Inches(0.3),
                 title, font_size=14, color=color, bold=True)
    add_text_box(slide6, Inches(1.1), y + Inches(0.4), Inches(10.5), Inches(0.6),
                 desc, font_size=11, color=LIGHT_GRAY)

# Data flow arrow
add_text_box(slide6, Inches(0.8), Inches(7.0), Inches(11), Inches(0.4),
             "📊 数据流：data/resume.json → readResume() → page.tsx(服务端) → ResumeView(客户端) → 各展示组件",
             font_size=11, color=MUTED)

# [图片占位] 此处可放架构图
add_rect(slide6, Inches(9.5), Inches(1.5), Inches(3.0), Inches(0.6), RGBColor(0x2A, 0x2A, 0x3A))
add_text_box(slide6, Inches(9.5), Inches(1.55), Inches(3.0), Inches(0.5),
             "📸 [此处放系统架构图]", font_size=10, color=MUTED, alignment=PP_ALIGN.CENTER)

print("Slide 6 done")

# ============================================================
# SLIDE 7: 核心功能展示 (1) - 公共页面
# ============================================================
slide7 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide7, DARK_BG)
add_title_bar(slide7, "05  核心功能展示 — 公共页面")
add_page_number(slide7, 7)

features_pub = [
    ("🌐 中英双语切换", "自主设计的LocalizedString数据结构\n每个文本字段存储 { zh, en } 双值\n语言选择持久化到 localStorage\nUI标签与数据内容同步切换"),
    ("🎨 暗色/亮色主题", "基于 next-themes 实现\n跟随系统偏好自动切换\nCSS Variables 驱动的设计令牌系统\n所有组件无缝适配两种主题"),
    ("✨ Framer Motion 动画", "滚动触发淡入动画 (FadeIn)\n视差滚动效果 (ParallaxSection)\n技能标签交错入场动画\n项目卡片展开/收起动画"),
    ("📱 全响应式设计", "移动端 → 平板 → 桌面端\nTailwind CSS 断点系统\n触摸友好的交互元素\n图片自适应优化"),
]

for i, (title, desc) in enumerate(features_pub):
    col = i % 2
    row = i // 2
    x = Inches(0.6 + col * 6.3)
    y = Inches(1.6 + row * 2.7)
    add_rect(slide7, x, y, Inches(5.9), Inches(2.4), RGBColor(0x1A, 0x1A, 0x2A))
    add_text_box(slide7, x + Inches(0.2), y + Inches(0.15), Inches(5.5), Inches(0.35),
                 title, font_size=16, color=WHITE, bold=True)
    add_text_box(slide7, x + Inches(0.2), y + Inches(0.6), Inches(5.5), Inches(1.6),
                 desc, font_size=11, color=LIGHT_GRAY)

# Placeholder for screenshot
add_rect(slide7, Inches(6.5), Inches(6.5), Inches(6.3), Inches(0.6), RGBColor(0x2A, 0x2A, 0x3A))
add_text_box(slide7, Inches(6.5), Inches(6.55), Inches(6.3), Inches(0.5),
             "📸 [此处放公共页面完整截图，展示暗色模式+英文界面]",
             font_size=10, color=MUTED, alignment=PP_ALIGN.CENTER)

print("Slide 7 done")

# ============================================================
# SLIDE 8: 核心功能展示 (2) - 管理面板 + 中文
# ============================================================
slide8 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide8, DARK_BG)
add_title_bar(slide8, "05  核心功能展示 — 管理面板与双语编辑")
add_page_number(slide8, 8)

features_admin = [
    ("🔐 JWT 安全认证",
     "• 密码验证后签发 JWT Token\n• HttpOnly Cookie 防 XSS 攻击\n• API 路由自动验证会话\n• 会话过期自动退出"),
    ("✏️ 可视化在线编辑",
     "• 所有内容在线编辑无需改代码\n• 基本信息 / 技能 / 经历 / 项目 / 联系方式\n• 实时保存到服务器 JSON 文件\n• 刷新即生效"),
    ("🌍 中英双语内容管理",
     "• 每个编辑区配备 中文|EN 切换标签\n• 同一字段两种语言独立编辑\n• 自动处理旧数据兼容（纯文本→双语对象）\n• 保存后公共页面立即支持切换"),
    ("🖼 图片上传与压缩",
     "• react-dropzone 拖拽上传\n• Sharp 服务端自动压缩（1200px, 80%质量）\n• 支持管理面板直接预览\n• 本地存储 + Cloudinary 可选"),
]

for i, (title, desc) in enumerate(features_admin):
    col = i % 2
    row = i // 2
    x = Inches(0.6 + col * 6.3)
    y = Inches(1.6 + row * 2.7)
    add_rect(slide8, x, y, Inches(5.9), Inches(2.4), RGBColor(0x1A, 0x1A, 0x2A))
    add_text_box(slide8, x + Inches(0.2), y + Inches(0.15), Inches(5.5), Inches(0.35),
                 title, font_size=16, color=WHITE, bold=True)
    add_text_box(slide8, x + Inches(0.2), y + Inches(0.6), Inches(5.5), Inches(1.6),
                 desc, font_size=11, color=LIGHT_GRAY)

# Placeholder for admin screenshot
add_rect(slide8, Inches(0.6), Inches(6.5), Inches(5.9), Inches(0.6), RGBColor(0x2A, 0x2A, 0x3A))
add_text_box(slide8, Inches(0.6), Inches(6.55), Inches(5.9), Inches(0.5),
             "📸 [此处放管理面板截图 - 编辑中文字段]",
             font_size=10, color=MUTED, alignment=PP_ALIGN.CENTER)
add_rect(slide8, Inches(6.8), Inches(6.5), Inches(5.9), Inches(0.6), RGBColor(0x2A, 0x2A, 0x3A))
add_text_box(slide8, Inches(6.8), Inches(6.55), Inches(5.9), Inches(0.5),
             "📸 [此处放公共页面中文模式截图]",
             font_size=10, color=MUTED, alignment=PP_ALIGN.CENTER)

print("Slide 8 done")

# ============================================================
# SLIDE 9: 技术难点与解决方案
# ============================================================
slide9 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide9, DARK_BG)
add_title_bar(slide9, "06  技术难点与 AI 辅助解决方案")
add_page_number(slide9, 9)

problems = [
    ("问题", "AI 解决方案", "结果"),
    ("Supabase 模块在 Webpack 中\n静态解析导致构建失败", "将 Supabase 函数抽取到独立文件\n使用动态 import() 延迟加载\n在 storage.ts 中按条件导入", "✅ 构建通过\n本地模式不依赖 Supabase"),
    ("checkAuth 用 PUT 发送空 {} \n意外覆写 resume.json", "Claude 分析错误链：空body →\nJSON.parse('{}') → 覆写文件\n新增 GET /api/auth 安全检测", "✅ 数据安全\n不再误写数据"),
    ("Education 和 Experience \n字段名不同但共用编辑器", "重构为泛型编辑器：接受 fields\n配置 { org, role, hasCurrent }\n动态决定字段映射", "✅ 一组代码\n处理两种数据类型"),
    ("客户端组件导入 fs/sharp \n等 Node.js 模块", "抽取 shared 类型到 localized.ts\n客户端从 localized.ts 导入\n服务端代码保持在 resume.ts", "✅ 编译通过\n客户端/服务端分离"),
    ("中英双语 TypeScript 类型\n迁移与向后兼容", "定义 LocalizedString 类型\nresolveLocalized() 同时接受\nstring | LocalizedString", "✅ 旧数据无缝兼容\n编辑时自动迁移"),
]

# Table header
for j, (header, x, w) in enumerate([("问题", 0.5, 4.0), ("AI 解决方案", 4.7, 4.0), ("结果", 8.9, 4.0)]):
    add_rect(slide9, Inches(x), Inches(1.5), Inches(w), Inches(0.5), INDIGO)
    add_text_box(slide9, Inches(x + 0.1), Inches(1.55), Inches(w - 0.2), Inches(0.4),
                 header, font_size=14, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

for i, (prob, solution, result) in enumerate(problems[1:]):
    y = Inches(2.1 + i * 1.0)
    bg_color = RGBColor(0x1A, 0x1A, 0x2A) if i % 2 == 0 else RGBColor(0x15, 0x15, 0x25)
    add_rect(slide9, Inches(0.5), y, Inches(12.3), Inches(0.9), bg_color)
    add_text_box(slide9, Inches(0.7), y + Inches(0.08), Inches(3.8), Inches(0.75),
                 prob, font_size=9, color=LIGHT_GRAY)
    add_text_box(slide9, Inches(4.9), y + Inches(0.08), Inches(3.8), Inches(0.75),
                 solution, font_size=9, color=LIGHT_GRAY)
    add_text_box(slide9, Inches(9.1), y + Inches(0.08), Inches(3.8), Inches(0.75),
                 result, font_size=9, color=RGBColor(0x22, 0xC5, 0x5E))

print("Slide 9 done")

# ============================================================
# SLIDE 10: 成果展示 - 截图占位
# ============================================================
slide10 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide10, DARK_BG)
add_title_bar(slide10, "07  成果展示 — 网站效果截图")
add_page_number(slide10, 10)

# Screenshot placeholders in a grid
screenshots = [
    ("公共页面 - 英文暗色模式", "展示完整的简历页面\nHeader + Skills + Experience\n+ Education + Projects + Contact"),
    ("公共页面 - 中文亮色模式", "展示语言切换后的中文界面\n所有内容切换为中文\nUI标签同步切换"),
    ("管理面板 - 登录界面", "密码输入 → JWT认证 →\n进入在线编辑面板"),
    ("管理面板 - 编辑中文字段", "基本信息编辑器\n语言切换标签选中'中文'\n实时编辑中文内容"),
    ("管理面板 - 项目编辑", "项目卡片编辑器\n图片上传 + Markdown描述\n标签管理"),
    ("移动端响应式展示", "手机/平板上的显示效果\n自适应布局\n触摸友好的交互"),
]

for i, (title, desc) in enumerate(screenshots):
    col = i % 3
    row = i // 3
    x = Inches(0.5 + col * 4.2)
    y = Inches(1.5 + row * 2.9)

    # Placeholder box
    add_rect(slide10, x, y, Inches(3.9), Inches(2.5), RGBColor(0x2A, 0x2A, 0x3A))
    add_text_box(slide10, x + Inches(0.3), y + Inches(0.3), Inches(3.3), Inches(0.4),
                 f"📸 {title}", font_size=13, color=WHITE, bold=True)
    add_text_box(slide10, x + Inches(0.3), y + Inches(0.9), Inches(3.3), Inches(1.0),
                 desc, font_size=10, color=MUTED)
    # Hint text
    add_text_box(slide10, x + Inches(0.3), y + Inches(2.0), Inches(3.3), Inches(0.4),
                 "← 请在此处插入截图", font_size=9, color=MUTED)

print("Slide 10 done")

# ============================================================
# SLIDE 11: 视频演示录制指南
# ============================================================
slide11 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide11, DARK_BG)
add_title_bar(slide11, "07  视频演示录制指南")
add_page_number(slide11, 11)

add_text_box(slide11, Inches(0.8), Inches(1.5), Inches(11), Inches(0.5),
             "📹 演示视频录制脚本（建议时长 8-10 分钟）", font_size=20, color=WHITE, bold=True)

video_script = [
    ("场景 1 — 项目概览 (1分钟)", "打开浏览器访问网站首页\n• 展示完整的作品集页面滚动浏览\n• 指出Framer Motion滚动动画效果\n• 介绍页面各区块：Header/Skills/Experience/Projects/Contact\n• 旁白：'这是一个由大模型Claude Code辅助开发的全栈双语作品集网站'"),
    ("场景 2 — 主题与语言切换 (1.5分钟)", "• 点击太阳/月亮图标切换暗色/亮色模式\n• 指出所有组件无缝适配主题变化\n• 点击语言切换按钮 '中文/EN'\n• 展示页面UI标签从英文变为中文\n• 说明：'双语内容均由管理面板自主填写，非自动翻译'"),
    ("场景 3 — 管理面板登录 (1分钟)", "• 在URL后加 /admin 进入管理页面\n• 展示密码输入界面\n• 输入密码并登录\n• 说明JWT安全认证机制"),
    ("场景 4 — 在线编辑内容 (2分钟)", "• 展示管理面板全貌（所有编辑区）\n• 切换到'中文'标签，编辑基本信息的中文内容\n• 点击'保存所有更改'\n• 返回公共页面刷新，展示中文内容已生效\n• 说明：'所有数据存储为JSON，支持本地和云存储'"),
    ("场景 5 — 技术亮点 (1.5分钟)", "• 展示项目目录结构（VS Code截图）\n• 指出关键文件：resume.ts(数据模型)、LanguageProvider.tsx(语言切换)\n• 展示代码片段：LocalizedString类型定义\n• 说明：'AI参与了从架构设计到代码实现的全部环节'"),
    ("场景 6 — 总结 (1分钟)", "• 总结大模型在开发中的作用\n• 对比传统开发方式的效率提升\n• 展望AI辅助编程的未来"),
]

for i, (title, content) in enumerate(video_script):
    y = Inches(2.1 + i * 0.85)
    add_text_box(slide11, Inches(0.8), y, Inches(4.0), Inches(0.3),
                 title, font_size=11, color=INDIGO, bold=True)
    add_text_box(slide11, Inches(0.8), y + Inches(0.3), Inches(11.5), Inches(0.55),
                 content, font_size=9, color=LIGHT_GRAY)

# [视频占位]
add_rect(slide11, Inches(4.0), Inches(6.8), Inches(5.3), Inches(0.5), RGBColor(0x44, 0x2A, 0x2A))
add_text_box(slide11, Inches(4.0), Inches(6.85), Inches(5.3), Inches(0.4),
             "🎬 [此处可嵌入最终演示视频或视频封面图]",
             font_size=10, color=RGBColor(0xEF, 0x44, 0x44), alignment=PP_ALIGN.CENTER)

print("Slide 11 done")

# ============================================================
# SLIDE 12: 总结与展望
# ============================================================
slide12 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide12, DARK_BG)
add_title_bar(slide12, "08  总结与展望")
add_page_number(slide12, 12)

# Left: Summary
add_text_box(slide12, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.5),
             "📋 项目总结", font_size=22, color=WHITE, bold=True)

summary_items = [
    "✅ 成功构建了一个功能完整的全栈双语作品集网站",
    "✅ 包含16个组件、4条API路由、完整认证系统",
    "✅ 支持中英双语独立编辑、主题切换、响应式布局",
    "✅ 大模型Claude Code参与了需求分析→架构设计→",
    "   编码实现→调试修复→迭代优化的全流程",
    "✅ 累计编写代码文件30+个，零行手写代码",
    "✅ 开发周期大幅缩短（传统3-5天 → AI辅助6-8小时）",
    "",
    "📊 人机分工：",
    "• AI负责：代码实现、类型检查、错误修复、文件创建",
    "• 人负责：需求决策、架构审查、质量把关、创意设计",
    "• 关键：人始终在决策循环中（Human-in-the-Loop）",
]
add_subtitle_text(slide12, Inches(0.8), Inches(2.2), Inches(5.5), Inches(4.8),
                  summary_items, font_size=12, color=LIGHT_GRAY)

# Right: Future
add_text_box(slide12, Inches(7.0), Inches(1.6), Inches(5.5), Inches(0.5),
             "🔮 对大模型应用的认识与展望", font_size=18, color=GOLD, bold=True)

future_items = [
    "对大模型软件开发的认识：",
    "• 大模型已能胜任90%的编码工作",
    "• 关键在于准确的提示工程（Prompt Engineering）",
    "• 开发者角色从'编码者'转向'架构师+审核者'",
    "• 复杂项目需要多轮迭代而非一次性生成",
    "",
    "未来方向：",
    "• 探索AI Agent多智能体协作开发",
    "• 大模型驱动的自动化测试与CI/CD集成",
    "• AI辅助的代码审查与安全审计",
    "• 低代码/无代码平台的AI赋能",
    "",
    "个人感悟：",
    "• 掌握AI工具是未来工程师的核心竞争力",
    "• 理解原理 > 背诵API （大模型补足了后者）",
    "• 创造力、判断力、沟通能力更加重要",
]
add_subtitle_text(slide12, Inches(7.0), Inches(2.2), Inches(5.5), Inches(5.0),
                  future_items, font_size=12, color=LIGHT_GRAY)

print("Slide 12 done")

# ============================================================
# SLIDE 13: 致谢
# ============================================================
slide13 = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide13, DARK_BG)
add_rect(slide13, Inches(0), Inches(0), prs.slide_width, Inches(0.06), INDIGO)

add_text_box(slide13, Inches(0.8), Inches(2.5), Inches(11.5), Inches(1.0),
             "感谢聆听", font_size=52, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

add_text_box(slide13, Inches(0.8), Inches(3.5), Inches(11.5), Inches(0.6),
             "Thank You for Listening", font_size=28, color=MUTED, alignment=PP_ALIGN.CENTER)

add_rect(slide13, Inches(5.5), Inches(4.2), Inches(2.3), Inches(0.04), INDIGO)

add_text_box(slide13, Inches(0.8), Inches(4.8), Inches(11.5), Inches(0.5),
             "基于 Claude Code 的智能双语作品集网站开发实践", font_size=16, color=MUTED, alignment=PP_ALIGN.CENTER)

add_text_box(slide13, Inches(0.8), Inches(5.5), Inches(11.5), Inches(0.5),
             "西南石油大学  |  Southwest Petroleum University", font_size=14, color=MUTED, alignment=PP_ALIGN.CENTER)

# SWPU logo bottom center
if os.path.exists(logo_path):
    slide13.shapes.add_picture(logo_path, Inches(5.9), Inches(6.0), Inches(1.3), Inches(1.3))

add_text_box(slide13, Inches(0.8), Inches(6.8), Inches(11.5), Inches(0.4),
             "联系方式：_______  |  指导教师：_______", font_size=11, color=MUTED, alignment=PP_ALIGN.CENTER)

print("Slide 13 done")

# ------- Save -------
output_path = "大模型新技术应用-智能双语作品集网站开发.pptx"
prs.save(output_path)
print(f"\nPPT saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
