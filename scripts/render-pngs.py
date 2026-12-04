from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)


def load_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def draw_centered_text(draw: ImageDraw.ImageDraw, box, text: str, font, fill):
    x1, y1, x2, y2 = box
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text((x1 + (x2 - x1 - tw) / 2, y1 + (y2 - y1 - th) / 2 - 2), text, font=font, fill=fill)


def render_comparison_png():
    W, H = 1600, 900
    img = Image.new("RGB", (W, H), "#0B1020")
    draw = ImageDraw.Draw(img)

    # Subtle vertical gradient
    for y in range(H):
        t = y / H
        r = int(10 + 7 * t)
        g = int(15 + 10 * t)
        b = int(30 + 22 * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    f_title = load_font(38, bold=True)
    f_sub = load_font(21)
    f_badge = load_font(16, bold=True)
    f_h2 = load_font(23, bold=True)
    f_card = load_font(19, bold=True)
    f_small = load_font(15)
    f_body = load_font(18)

    draw.text((70, 48), "Why AI Still Feels Like Extra Work — And How Anna Changes It", font=f_title, fill="#F8FAFC")
    draw.text((70, 102), "From fragmented tool-juggling to one AI-native messenger  ·  Built by Causis Research", font=f_sub, fill="#94A3B8")

    # Left panel
    draw.rounded_rectangle([70, 160, 765, 815], radius=24, fill="#131B2E", outline="#334155", width=2)
    draw.rounded_rectangle([100, 190, 370, 228], radius=19, fill="#3F1D2B")
    draw_centered_text(draw, [100, 190, 370, 228], "TODAY: FRAGMENTED AI", f_badge, "#FB7185")
    draw.text((100, 246), "You act as the manual router between tools", font=f_h2, fill="#E2E8F0")

    draw.rounded_rectangle([290, 315, 545, 385], radius=16, fill="#1E293B", outline="#FB7185", width=2)
    draw_centered_text(draw, [290, 315, 545, 385], "You (Overloaded)", f_h2, "#F8FAFC")

    # Lines
    draw.line([(350, 385), (200, 485)], fill="#64748B", width=3)
    draw.line([(417, 385), (417, 485)], fill="#64748B", width=3)
    draw.line([(485, 385), (635, 485)], fill="#64748B", width=3)

    left_boxes = [
        (105, "Chatbot Tab", "Copy-paste context"),
        (322, "Agent Builder", "Manual workflows"),
        (540, "Team Chat", "Disconnected threads"),
    ]
    for x, title, sub in left_boxes:
        draw.rounded_rectangle([x, 485, x + 190, 575], radius=14, fill="#1E293B", outline="#475569", width=2)
        draw_centered_text(draw, [x, 496, x + 190, 535], title, f_card, "#E2E8F0")
        draw_centered_text(draw, [x, 535, x + 190, 566], sub, f_small, "#94A3B8")

    draw.rounded_rectangle([105, 625, 730, 775], radius=16, fill="#1D1526", outline="#6B213A", width=2)
    draw.text((132, 646), "The Hidden Workflow Tax:", font=f_card, fill="#FDA4AF")
    draw.text((132, 684), "• Switching across 5–6 tabs for one deliverable", font=f_body, fill="#CBD5E1")
    draw.text((132, 720), "• Re-explaining context and babysitting every step", font=f_body, fill="#CBD5E1")

    # Right panel
    draw.rounded_rectangle([805, 160, 1530, 815], radius=24, fill="#101B33", outline="#38BDF8", width=3)
    draw.rounded_rectangle([835, 190, 1170, 228], radius=19, fill="#133A4B")
    draw_centered_text(draw, [835, 190, 1170, 228], "ANNA: AI-NATIVE MESSENGER", f_badge, "#38BDF8")
    draw.text((835, 246), "Humans manage Anna. Anna manages the AI.", font=f_h2, fill="#F8FAFC")

    draw.rounded_rectangle([1025, 305, 1310, 368], radius=16, fill="#1E293B", outline="#94A3B8", width=2)
    draw_centered_text(draw, [1025, 305, 1310, 368], "You + Team (Set Goal)", f_card, "#F8FAFC")

    draw.line([(1167, 368), (1167, 420)], fill="#38BDF8", width=4)

    draw.rounded_rectangle([975, 420, 1360, 504], radius=20, fill="#4F46E5", outline="#22D3EE", width=2)
    draw_centered_text(draw, [975, 428, 1360, 470], "Anna (@annaos_ai)", f_h2, "#FFFFFF")
    draw_centered_text(draw, [975, 468, 1360, 498], "Organizes AI colleagues · Coordinates work", f_small, "#E0F2FE")

    draw.line([(1060, 504), (955, 560)], fill="#38BDF8", width=3)
    draw.line([(1167, 504), (1167, 560)], fill="#38BDF8", width=3)
    draw.line([(1275, 504), (1380, 560)], fill="#38BDF8", width=3)

    for x, label in [(855, "RESEARCH"), (1070, "CONTENT"), (1285, "GROWTH")]:
        draw.rounded_rectangle([x, 560, x + 195, 624], radius=14, fill="#172647", outline="#6366F1", width=2)
        draw_centered_text(draw, [x, 560, x + 195, 624], label, f_card, "#C7D2FE")

    draw.rounded_rectangle([855, 660, 1480, 775], radius=16, fill="#0F2A3B", outline="#34D399", width=2)
    draw.text((882, 680), "NEEDS YOU · Human-in-the-Loop Decision", font=f_card, fill="#34D399")
    draw.text((882, 718), "Completed draft ready for review —  [ Change ]   [ Approve ]", font=f_body, fill="#E2E8F0")

    draw.text((70, 845), "Private preview waitlist: https://annaos.ai/  ·  @annaos_ai  ·  Causis Research", font=f_small, fill="#64748B")
    img.save(ASSETS_DIR / "01-fragmented-ai-vs-anna.png", "PNG")


def render_flow_png():
    W, H = 1600, 900
    img = Image.new("RGB", (W, H), "#090E1A")
    draw = ImageDraw.Draw(img)

    for y in range(H):
        t = y / H
        draw.line([(0, y), (W, y)], fill=(int(9 + 9 * t), int(14 + 12 * t), int(26 + 24 * t)))

    f_title = load_font(40, bold=True)
    f_sub = load_font(21)
    f_h2 = load_font(25, bold=True)
    f_num = load_font(24, bold=True)
    f_body = load_font(19)
    f_chip = load_font(16, bold=True)
    f_small = load_font(16)

    draw.text((80, 48), "How Anna Works: One Conversation, Coordinated Execution", font=f_title, fill="#F8FAFC")
    draw.text((80, 104), "No agent wiring required — describe the outcome and stay in control of key decisions", font=f_sub, fill="#94A3B8")

    # Step 1
    draw.rounded_rectangle([80, 195, 520, 755], radius=24, fill="#131C31", outline="#334155", width=2)
    draw.ellipse([115, 232, 173, 290], fill="#6366F1")
    draw_centered_text(draw, [115, 232, 173, 290], "1", f_num, "#FFFFFF")
    draw.text((192, 245), "You Set the Goal", font=f_h2, fill="#F8FAFC")
    draw.text((115, 320), "Start a natural conversation just", font=f_body, fill="#CBD5E1")
    draw.text((115, 348), "like messaging a teammate:", font=f_body, fill="#CBD5E1")
    draw.rounded_rectangle([115, 400, 485, 470], radius=14, fill="#1E293B", outline="#475569", width=2)
    draw.text((138, 422), '"Draft the investor update"', font=f_body, fill="#F1F5F9")
    draw.rounded_rectangle([115, 490, 485, 560], radius=14, fill="#1E293B", outline="#475569", width=2)
    draw.text((138, 512), '"Plan the team offsite"', font=f_body, fill="#F1F5F9")
    draw.text((115, 650), "Zero prompt-engineering pipelines", font=f_small, fill="#94A3B8")
    draw.text((115, 678), "or manual model switching.", font=f_small, fill="#94A3B8")

    # Arrow 1->2
    draw.polygon([(536, 456), (566, 475), (536, 494)], fill="#38BDF8")

    # Step 2
    draw.rounded_rectangle([580, 195, 1020, 755], radius=24, fill="#131C31", outline="#6366F1", width=3)
    draw.ellipse([615, 232, 673, 290], fill="#4F46E5")
    draw_centered_text(draw, [615, 232, 673, 290], "2", f_num, "#FFFFFF")
    draw.text((692, 245), "Anna Organizes AI", font=f_h2, fill="#F8FAFC")
    draw.text((615, 320), "Anna brings in specialist AI", font=f_body, fill="#CBD5E1")
    draw.text((615, 348), "colleagues and coordinates them:", font=f_body, fill="#CBD5E1")

    chips = [
        (615, 405, "RESEARCH", "#6366F1", "#C7D2FE"),
        (810, 405, "CONTENT", "#6366F1", "#C7D2FE"),
        (615, 475, "GROWTH", "#06B6D4", "#A5F3FC"),
        (810, 475, "MARKET INTEL", "#06B6D4", "#A5F3FC"),
        (615, 545, "ADMIN / OPS", "#38BDF8", "#BAE6FD"),
        (810, 545, "SUPPORT", "#38BDF8", "#BAE6FD"),
    ]
    for cx, cy, label, outline, fg in chips:
        draw.rounded_rectangle([cx, cy, cx + 175, cy + 52], radius=12, fill="#1B2A4A", outline=outline, width=2)
        draw_centered_text(draw, [cx, cy, cx + 175, cy + 52], label, f_chip, fg)

    draw.text((615, 650), "Humans & AI stay in one shared", font=f_small, fill="#94A3B8")
    draw.text((615, 678), "conversational workspace.", font=f_small, fill="#94A3B8")

    # Arrow 2->3
    draw.polygon([(1036, 456), (1066, 475), (1036, 494)], fill="#38BDF8")

    # Step 3
    draw.rounded_rectangle([1080, 195, 1520, 755], radius=24, fill="#131C31", outline="#22D3EE", width=3)
    draw.ellipse([1115, 232, 1173, 290], fill="#06B6D4")
    draw_centered_text(draw, [1115, 232, 1173, 290], "3", f_num, "#082F49")
    draw.text((1192, 245), "You Make the Call", font=f_h2, fill="#F8FAFC")
    draw.text((1115, 320), "Anna brings back finished work", font=f_body, fill="#CBD5E1")
    draw.text((1115, 348), "and only surfaces real decisions:", font=f_body, fill="#CBD5E1")

    draw.rounded_rectangle([1115, 405, 1485, 588], radius=18, fill="#0E2538", outline="#34D399", width=2)
    draw.text((1140, 428), "NEEDS YOU", font=f_chip, fill="#34D399")
    draw.text((1140, 464), "Pricing page, version B", font=f_h2, fill="#F8FAFC")
    draw.rounded_rectangle([1140, 515, 1278, 562], radius=10, fill="#1E293B", outline="#64748B", width=2)
    draw_centered_text(draw, [1140, 515, 1278, 562], "Change", f_chip, "#E2E8F0")
    draw.rounded_rectangle([1298, 515, 1458, 562], radius=10, fill="#10B981")
    draw_centered_text(draw, [1298, 515, 1458, 562], "Approve", f_chip, "#052E24")

    draw.text((1115, 650), "Results, not more tabs.", font=f_small, fill="#94A3B8")
    draw.text((1115, 678), "Decisions, not busywork.", font=f_small, fill="#94A3B8")

    draw.text((80, 825), "@annaos_ai  ·  Private preview waitlist open at https://annaos.ai/  ·  A product by Causis Research", font=f_small, fill="#64748B")
    img.save(ASSETS_DIR / "02-how-anna-works-flow.png", "PNG")


if __name__ == "__main__":
    render_comparison_png()
    render_flow_png()
    print("Rendered PNG diagrams successfully.")
