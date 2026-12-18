import math
from pathlib import Path
from PIL import Image, ImageDraw

W, H = 1280, 2772
CX, CY = W // 2, H // 2
COLORS = [
    (0x42, 0x85, 0xF4),  # Blue
    (0xEA, 0x43, 0x35),  # Red
    (0xFB, 0xBC, 0x05),  # Yellow
    (0x34, 0xA8, 0x53),  # Green
]

def render_part(out_dir: Path, frames: int, loop_mode: bool):
    out_dir.mkdir(parents=True, exist_ok=True)
    for i in range(frames):
        t = i / max(1, frames - 1)
        img = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(img)

        angle = t * math.pi * (2 if loop_mode else 1)
        radius = 160 if loop_mode else (240 * (1 - 0.33 * t))
        dot_r = 34 + (8 * math.sin(angle) if loop_mode else 0)

        for idx, col in enumerate(COLORS):
            a = angle + idx * (math.pi / 2)
            x = CX + math.cos(a) * radius
            y = CY + math.sin(a) * radius
            d.ellipse((x - dot_r, y - dot_r, x + dot_r, y + dot_r), fill=col)

        if loop_mode:
            ring_r = 110
            d.ellipse((CX - ring_r, CY - ring_r, CX + ring_r, CY + ring_r), outline=(243, 232, 255), width=16)

        img.save(out_dir / f"{i:04d}.png", optimize=True)

def main():
    base = Path("build_google")
    render_part(base / "part0", 30, loop_mode=False)
    render_part(base / "part1", 60, loop_mode=True)

if __name__ == "__main__":
    main()
