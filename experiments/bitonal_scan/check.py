"""Run the source-quality controls in CHECK.md without opening target leaves."""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import affine_transform, gaussian_filter
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plate_corpus"))
from v2_effres import measure, true_factor


# PDF page, catalogue ID, existing local impression box, object dimensions.
CONTROLS = (
    (80, "M-134", (48, 298, 273, 539), (30.2, 30.2)),
    (82, "M-147", (547, 348, 765, 560), (27.1, 26.7)),
    (110, "M-301", (346, 317, 577, 560), (28.7, 28.7)),
    (116, "M-319", (309, 68, 536, 291), (28.2, 29.2)),
    (201, "H-8", (205, 187, 743, 720), (66.0, 66.0)),
)


def descreen(pixels):
    return gaussian_filter(pixels.astype(np.float32), sigma=2)[::2, ::2]


def correlation(left, right):
    return float(np.corrcoef(left.ravel(), right.ravel())[0, 1])


def planted_control():
    y, x = np.indices((240, 240))
    level = 0.12 + 0.76 * (x + y) / (x.max() + y.max())
    yy, xx = np.indices((6, 6))
    order = np.argsort(((xx - 2.5) ** 2 + (yy - 2.5) ** 2).ravel(), kind="stable")
    threshold = ((np.argsort(order).reshape(6, 6) + 0.5) / 36)[y % 6, x % 6]
    core = np.s_[6:-6, 6:-6]
    truth = level[::2, ::2][core]
    screen = correlation(truth, descreen(255 * (level > threshold))[core])
    flattened = correlation(truth, descreen(255 * (level > 0.5))[core])
    return {"screen_r": screen, "flattened_r": flattened,
            "passed": screen >= 0.95 and flattened < 0.95}


def page_alignment(local, archived):
    # Optimize on low-resolution layout to avoid fitting individual signs.
    grid = (96, 136)
    reference = gaussian_filter(np.asarray(local.resize(grid, Image.Resampling.BOX), float), 1)
    candidate = gaussian_filter(np.asarray(archived.resize(grid, Image.Resampling.BOX), float), 1)

    def loss(parameters):
        scale_y, scale_x, shift_y, shift_x = parameters
        aligned = affine_transform(candidate, np.diag([scale_y, scale_x]),
                                   offset=[shift_y, shift_x], order=1, cval=255)
        return -correlation(reference[8:-8, 8:-8], aligned[8:-8, 8:-8])

    fit = minimize(loss, (1, 1, 0, 0), method="Powell",
                   bounds=((0.85, 1.15), (0.85, 1.15), (-13, 13), (-13, 13)))
    scale_y, scale_x, shift_y, shift_x = fit.x
    matrix = (scale_x, scale_y)
    offset = (shift_x / grid[0], shift_y / grid[1])
    return -fit.fun, matrix, offset


def measure_control(scan_dir, local_dir, control):
    page, identifier, box, dimensions = control
    with Image.open(scan_dir / f"{page - 1:04d}.jp2") as scan:
        archived = scan.convert("L")
    with Image.open(local_dir / f"v1-{page:03d}-{page - 1:03d}.jpg") as scan:
        local = scan.convert("L")
    layout_r, matrix, offset = page_alignment(local, archived)
    result = {"page": page, "leaf": page - 1, "id": identifier,
              "layout_r": round(layout_r, 4), "passed": False}
    if layout_r < 0.65:
        return result

    bounds = tuple(round((coordinate / local.size[i % 2] * matrix[i % 2]
                          + offset[i % 2]) * archived.size[i % 2])
                   for i, coordinate in enumerate(box))
    # The locator is approximate, so use an inner region for the quality measures.
    filtered = descreen(np.asarray(archived.crop(bounds))).clip(0, 255)
    rows, cols = (int(n * 0.10) for n in filtered.shape)
    core = filtered[rows:-rows, cols:-cols]
    grey = float(((core > 40) & (core < 215)).mean())
    quality = measure(Image.fromarray(core.astype(np.uint8)))
    factor = true_factor(quality)
    nominal = np.sqrt(filtered.size / (dimensions[0] * dimensions[1]))
    effective = nominal / factor
    result.update(bounds=bounds, nominal_px_mm=round(nominal, 3),
                  grid_ratio=quality["grid_ratio"], factor=factor,
                  effective_px_mm=round(effective, 3), midgrey=round(grey, 4),
                  passed=bool(effective >= 10 and grey >= 0.10))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan-dir", type=Path)
    parser.add_argument("--local-dir", type=Path)
    args = parser.parse_args()
    control = planted_control()
    output = {"planted": control}
    if args.scan_dir and control["passed"]:
        if not args.local_dir:
            parser.error("--scan-dir requires --local-dir")
        output["controls"] = [measure_control(args.scan_dir, args.local_dir, item)
                              for item in CONTROLS]
        output["numeric_passes"] = sum(row["passed"] for row in output["controls"])
    print(json.dumps(output, indent=2))
    if not control["passed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
