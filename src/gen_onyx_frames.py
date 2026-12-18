import math
from pathlib import Path
from PIL import Image, ImageDraw

W, H = 1280, 2772
CX, CY = W // 2, H // 2

def render_part(out_dir: Path, frames: int, loop_mode: bool):
    out_dir.mkdir(parents=True, exist_ok=True)
    for i in range(frames):
        t = i / max(1, frames - 1)
        img = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(img)

        progress = t if not loop_mode else 1.0
        phase = t * math.pi if not loop_mode else t * math.pi * 2
        pulse = 0.65 + 0.35 * math.sin(phase)

        for s in range(6, 0, -1):
            r = int(260 * (0.35 + 0.65 * progress) * (s / 6))
            alpha = int(28 * (s / 6) * pulse)
            d.ellipse((CX - r, CY - r, CX + r, CY + r), fill=(126, 34, 206))
            _ = alpha

        r_main = int(170 * (0.4 + 0.6 * progress))
        d.ellipse((CX - r_main, CY - r_main, CX + r_main, CY + r_main), outline=(168, 85, 247), width=14)

        start_deg = math.degrees(phase)
        d.arc(
            (CX - r_main - 42, CY - r_main - 42, CX + r_main + 42, CY + r_main + 42),
            start=start_deg,
            end=start_deg + 120,
            fill=(192, 132, 252),
            width=12,
        )
        img.save(out_dir / f"{i:04d}.png", optimize=True)

def main():
    base = Path("build_onyx")
    render_part(base / "part0", 30, loop_mode=False)
    render_part(base / "part1", 60, loop_mode=True)

if __name__ == "__main__":
    main()
