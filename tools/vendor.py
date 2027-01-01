"""Install the icons, fonts and notices used in the Django templates."""

from pathlib import Path

dest = Path("learning/static/learning")
icons = "box book-open graduation-cap chart-no-axes-column user-round search chevron-down chevron-right arrow-right bookmark bookmark-check rotate-ccw rotate-3d plus minus maximize minimize scan eye eye-off x layers map-pin lightbulb external-link tags mouse-pointer-2 info panel-left panel-right check arrow-left timer play pause expand focus bone target crosshair list filter circle-help move-3d heart-pulse library"
for name in icons.split():
    (dest / f"icons/{name}.svg").write_bytes(
        Path(f"node_modules/lucide-static/icons/{name}.svg").read_bytes()
    )
fonts = ["inter", "space-grotesk"]
for font in fonts:
    source = Path(f"node_modules/@fontsource-variable/{font}/files")
    (dest / f"{font}.woff2").write_bytes(
        (source / f"{font}-latin-wght-normal.woff2").read_bytes()
    )

packages = ["three", "lucide-static"] + [f"@fontsource-variable/{font}" for font in fonts]
(dest / "third-party.txt").write_text(
    "\n\n".join(
        p + "\n" + Path(f"node_modules/{p}/LICENSE").read_text().replace(" \n", "\n")
        for p in packages
    )
)
