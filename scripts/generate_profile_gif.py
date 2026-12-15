"""Generate a high-resolution animated GitHub profile banner from SVG."""
from __future__ import annotations

import io
import math
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "profile-hero.svg"
OUTPUT = ROOT / "assets" / "profile-hero.gif"

# Keep the SVG's native dimensions: downscaling made the previous banner soft.
WIDTH = 1600
HEIGHT = 500
FRAME_COUNT = 12
FRAME_DURATION_MS = 120
PALETTE_COLORS = 256


def cubic_bezier(
    p0: tuple[float, float],
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    t: float,
) -> tuple[float, float]:
    u = 1.0 - t
    x = (
        u**3 * p0[0]
        + 3 * u**2 * t * p1[0]
        + 3 * u * t**2 * p2[0]
        + t**3 * p3[0]
    )
    y = (
        u**3 * p0[1]
        + 3 * u**2 * t * p1[1]
        + 3 * u * t**2 * p2[1]
        + t**3 * p3[1]
    )
    return x, y


def make_frame(base: Image.Image, frame_index: int) -> Image.Image:
    phase = 2.0 * math.pi * frame_index / FRAME_COUNT
    travel = (1.0 - math.cos(phase)) / 2.0
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Light signals travel along the connectors without moving any text.
    signal_points = (
        cubic_bezier((1170, 183), (1230, 183), (1230, 138), (1290, 138), travel),
        cubic_bezier((1170, 183), (1230, 183), (1230, 313), (1290, 313), travel),
        (1045, 238 + 50 * travel),
        (1420, 198 + 60 * travel),
    )

    for index, (x, y) in enumerate(signal_points):
        radius = 5.5 if index < 2 else 4.5
        # A restrained halo plus a crisp bright core.
        draw.ellipse(
            (x - radius * 3, y - radius * 3, x + radius * 3, y + radius * 3),
            fill=(105, 230, 215, 48),
        )
        draw.ellipse(
            (x - radius, y - radius, x + radius, y + radius),
            fill=(185, 250, 230, 235),
        )
        draw.ellipse(
            (x - radius * 0.38, y - radius * 0.38, x + radius * 0.38, y + radius * 0.38),
            fill=(255, 255, 255, 250),
        )

    return Image.alpha_composite(base, overlay).convert("RGB")


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"SVG source not found: {SOURCE}")

    svg_png = cairosvg.svg2png(
        url=str(SOURCE),
        output_width=WIDTH,
        output_height=HEIGHT,
    )
    base = Image.open(io.BytesIO(svg_png)).convert("RGBA")

    rgb_frames = [make_frame(base, index) for index in range(FRAME_COUNT)]

    # Build one shared 256-colour palette from every frame, so subtle cyan,
    # violet, and white animation highlights are represented too.
    palette_atlas = Image.new("RGB", (WIDTH, HEIGHT * FRAME_COUNT))
    for index, frame in enumerate(rgb_frames):
        palette_atlas.paste(frame, (0, index * HEIGHT))

    palette = palette_atlas.quantize(
        colors=PALETTE_COLORS,
        method=Image.Quantize.MEDIANCUT,
    )

    indexed_frames = [
        frame.quantize(
            palette=palette,
            dither=Image.Dither.FLOYDSTEINBERG,
        )
        for frame in rgb_frames
    ]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    indexed_frames[0].save(
        OUTPUT,
        format="GIF",
        save_all=True,
        append_images=indexed_frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        optimize=False,
        disposal=2,
    )

    # Fail the workflow if output regresses to a low-resolution or
    # single-frame image.
    with Image.open(OUTPUT) as generated:
        if generated.size != (WIDTH, HEIGHT):
            raise RuntimeError(f"Unexpected GIF dimensions: {generated.size}")
        if getattr(generated, "n_frames", 1) != FRAME_COUNT:
            raise RuntimeError(f"Expected {FRAME_COUNT} frames, got {generated.n_frames}")

    print(
        f"Generated {OUTPUT} ({OUTPUT.stat().st_size:,} bytes, "
        f"{FRAME_COUNT} frames, {WIDTH}x{HEIGHT}, "
        f"{PALETTE_COLORS}-colour shared palette)."
    )


if __name__ == "__main__":
    main()
