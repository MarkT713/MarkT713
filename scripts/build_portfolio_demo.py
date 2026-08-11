from __future__ import annotations

import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "assets" / "source"
SLIDES = ROOT / "assets" / "slides"
OUTPUT = ROOT / "assets"
SLIDES.mkdir(parents=True, exist_ok=True)

WIDTH, HEIGHT = 1280, 720
BG = "#071727"
PANEL = "#10263b"
TEXT = "#edf6ff"
MUTED = "#9fc3df"
BLUE = "#43a8ff"
GREEN = "#42e3a4"
AMBER = "#ffc95a"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(BOLD if bold else FONT, size)


def wrapped(draw: ImageDraw.ImageDraw, text: str, xy: tuple[int, int], width: int, size: int, color: str = TEXT, bold: bool = False, spacing: int = 7) -> int:
    chars = max(15, int(width / (size * 0.56)))
    lines = textwrap.wrap(text, width=chars)
    y = xy[1]
    for line in lines:
        draw.text((xy[0], y), line, font=font(size, bold), fill=color)
        y += size + spacing
    return y


def base(eyebrow: str, title: str, subtitle: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((32, 26, WIDTH - 32, HEIGHT - 26), radius=26, fill=PANEL, outline="#254861", width=2)
    draw.text((62, 54), eyebrow.upper(), font=font(17, True), fill=BLUE)
    draw.text((62, 84), title, font=font(38, True), fill=TEXT)
    wrapped(draw, subtitle, (62, 136), 1110, 20, MUTED)
    return image, draw


def screenshot_panel(image: Image.Image, source_name: str, crop_height: int | None = None) -> None:
    source = Image.open(SOURCE / source_name).convert("RGB")
    if crop_height:
        source = source.crop((0, 0, source.width, min(source.height, crop_height)))
    panel = ImageOps.contain(source, (730, 485), Image.Resampling.LANCZOS)
    x = 510 + (730 - panel.width) // 2
    y = 196 + (485 - panel.height) // 2
    shadow = Image.new("RGB", (panel.width + 16, panel.height + 16), "#05101b")
    image.paste(shadow, (x - 8, y - 8))
    image.paste(panel, (x, y))


def bullets(draw: ImageDraw.ImageDraw, items: list[tuple[str, str]], start_y: int = 220) -> None:
    y = start_y
    for label, detail in items:
        draw.ellipse((64, y + 5, 76, y + 17), fill=GREEN)
        draw.text((90, y), label, font=font(22, True), fill=TEXT)
        y = wrapped(draw, detail, (90, y + 31), 380, 17, MUTED, spacing=5) + 18


slides: list[Path] = []

image, draw = base(
    "Portfolio walkthrough",
    "Secure, Cost-Aware AI Integrations",
    "Mark Testa · IT operations experience translated into inspectable AI workflow engineering",
)
draw.text((70, 245), "Operational workflows", font=font(29, True), fill=GREEN)
draw.text((70, 295), "Identity & authorization", font=font(29, True), fill=BLUE)
draw.text((70, 345), "Human approval", font=font(29, True), fill=AMBER)
draw.text((70, 395), "Evaluations, Docker & CI", font=font(29, True), fill=GREEN)
draw.text((70, 445), "Measured token-cost discipline", font=font(29, True), fill=BLUE)
draw.rounded_rectangle((720, 245, 1170, 475), radius=24, fill="#071727", outline="#346280", width=2)
draw.text((765, 285), "Python · FastAPI · RAG", font=font(27, True), fill=TEXT)
draw.text((765, 340), "Entra ID · AI Agents", font=font(27, True), fill=TEXT)
draw.text((765, 395), "Pytest · Docker · CI", font=font(27, True), fill=TEXT)
draw.text((70, 610), "github.com/MarkT713", font=font(25, True), fill=BLUE)
path = SLIDES / "01-title.png"; image.save(path); slides.append(path)

image, draw = base(
    "Workflow + cost engineering",
    "AI Service Desk Copilot",
    "Deterministic control plane with bounded model routes, explicit escalation, and human-approved ticket actions",
)
bullets(draw, [
    ("83.34%", "fewer modeled content tokens"),
    ("95.80%", "lower illustrative modeled cost"),
    ("100/100", "deterministic fixture conformance"),
    ("Honest boundary", "synthetic replay—not provider billing or production savings"),
])
screenshot_panel(image, "service-desk.png", 560)
path = SLIDES / "02-service-desk.png"; image.save(path); slides.append(path)

image, draw = base(
    "Identity + retrieval security",
    "Permission-Aware Enterprise RAG",
    "Authorization removes inaccessible documents before scoring, extraction, citations, diagnostics, or cache use",
)
bullets(draw, [
    ("Microsoft Entra", "tenant, audience, scope, role, and signing-key validation"),
    ("Fail closed", "exactly one configured RAG role; no privilege composition"),
    ("Grounded", "exact source quotes, versions, abstention, and audit evidence"),
])
screenshot_panel(image, "enterprise-rag.png", 900)
path = SLIDES / "03-enterprise-rag.png"; image.save(path); slides.append(path)

image, draw = base(
    "Domain integration",
    "Dental AI Receptionist",
    "After-hours intake becomes a structured staff-review card—not an uncontrolled booking or clinical diagnosis",
)
bullets(draw, [
    ("Real workflow", "transcript → safety policy → approval queue → mock PMS"),
    ("Human controlled", "staff approves, requests information, or rejects"),
    ("Synthetic only", "no real patients, credentials, or production PMS connection"),
])
screenshot_panel(image, "dental-receptionist.png", 900)
path = SLIDES / "04-dental.png"; image.save(path); slides.append(path)

image, draw = base(
    "Evaluation + governance",
    "GuardBench",
    "Provider-neutral red-team evaluation with deterministic gates, bound artifacts, repeated trials, and independent approval",
)
bullets(draw, [
    ("32 cases", "prompt injection, leakage, tools, hallucination, fairness, robustness"),
    ("Fail closed", "critical/high failures and unbound replay evidence block release"),
    ("Separation of duties", "an automated pass still awaits human approval"),
])
screenshot_panel(image, "guardbench.png", 900)
path = SLIDES / "05-guardbench.png"; image.save(path); slides.append(path)

image, draw = base(
    "Employer takeaway",
    "AI connected to operational systems",
    "The portfolio is designed for inspection: synthetic fixtures, tests, evaluations, threat boundaries, releases, and passing CI",
)
draw.text((72, 255), "Build", font=font(31, True), fill=GREEN)
draw.text((250, 255), "Integrate", font=font(31, True), fill=BLUE)
draw.text((465, 255), "Evaluate", font=font(31, True), fill=AMBER)
draw.text((670, 255), "Control", font=font(31, True), fill=GREEN)
draw.text((865, 255), "Optimize", font=font(31, True), fill=BLUE)
wrapped(draw, "Target roles: AI Integration Engineer · AI Automation Engineer · Applied AI Engineer · AI Solutions Engineer", (72, 355), 1080, 27, TEXT, True, 11)
draw.rounded_rectangle((70, 505, 1210, 595), radius=18, fill="#071727", outline="#346280", width=2)
draw.text((125, 532), "Explore the evidence → github.com/MarkT713", font=font(29, True), fill=BLUE)
path = SLIDES / "06-close.png"; image.save(path); slides.append(path)

concat = OUTPUT / "portfolio-demo.concat.txt"
concat.write_text("".join(f"file '{slide.as_posix()}'\nduration 7\n" for slide in slides) + f"file '{slides[-1].as_posix()}'\n")
mp4 = OUTPUT / "mark-testa-ai-portfolio-demo.mp4"
subprocess.run([
    "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
    "-movflags", "+faststart", str(mp4),
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

gif = OUTPUT / "portfolio-demo.gif"
palette = OUTPUT / "portfolio-demo-palette.png"
filters = "fps=2,scale=800:-1:flags=lanczos"
subprocess.run(["ffmpeg", "-y", "-i", str(mp4), "-vf", f"{filters},palettegen=max_colors=96", str(palette)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run(["ffmpeg", "-y", "-i", str(mp4), "-i", str(palette), "-lavfi", f"{filters}[x];[x][1:v]paletteuse=dither=bayer", str(gif)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
palette.unlink(missing_ok=True)
concat.unlink(missing_ok=True)
print({"slides": len(slides), "mp4_bytes": mp4.stat().st_size, "gif_bytes": gif.stat().st_size})
