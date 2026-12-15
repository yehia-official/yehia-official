"""Generate a lightweight animated GitHub profile banner from the SVG source."""
from __future__ import annotations

import io
import math
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "profile-hero.svg"
OUTPUT = ROOT / "assets" / "profile-hero.gif"

WIDTH = 960
HEIGHT = 300
FRAME_COUNT = 12
FRAME_DURATION_MS = 120
PALETTE_COLORS = 48


def cubic_bezier(p0, p1, p2, p3, t: float) -> tuple[float, float]:
    u = 1.0 - t
    x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
    y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
    return x, y


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"SVG source not found: {SOURCE}")

    svg_png = cairosvg.svg2png(
        url=str(SOURCE),
        output_width=WIDTH,
        output_height=HEIGHT,
    )
    base = Image.open(io.BytesIO(svg_png)).convert("RGBA")
    scale = WIDTH / 1600.0

    # One shared palette keeps the static artwork stable between frames,
    # improving both text clarity and GIF compression.
    palette = base.convert("RGB").quantize(
        colors=PALETTE_COLORS,
        method=Image.Quantize.MEDIANCUT,
    )

    frames: list[Image.Image] = []
    for frame_index in range(FRAME_COUNT):
        phase = 2.0 * math.pi * frame_index / FRAME_COUNT
        travel = (1.0 - math.cos(phase)) / 2.0  # seamless out-and-back motion
        overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)

        # Small luminous signals travel through the product-system diagram.
        signal_points = (
            cubic_bezier((1170, 183), (1230, 183), (1230, 138), (1290, 138), travel),
            cubic_bezier((1170, 183), (1230, 183), (1230, 313), (1290, 313), travel),
            (1045, 238 + 50 * travel),
            (1420, 198 + 60 * travel),
        )

        for index, (source_x, source_y) in enumerate(signal_points):
            x = source_x * scale
            y = source_y * scale
            radius = (3.5 if index < 2 else 3.0) * scale
            draw.ellipse(
                (x - radius * 3, y - radius * 3, x + radius * 3, y + radius * 3),
                fill=(105, 230, 215, 65),
            )
            draw.ellipse(
                (x - radius, y - radius, x + radius, y + radius),
                fill=(185, 250, 230, 235),
            )
            draw.ellipse(
                (
                    x - radius * 0.4,
                    y - radius * 0.4,
                    x + radius * 0.4,
                    y + radius * 0.4,
                ),
                fill=(255, 255, 255, 245),
            )

        frame = Image.alpha_composite(base, overlay).convert("RGB")
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(
        f"Generated {OUTPUT} ({OUTPUT.stat().st_size:,} bytes, "
        f"{FRAME_COUNT} frames, {WIDTH}x{HEIGHT})."
    )


if __name__ == "__main__":
    main()
