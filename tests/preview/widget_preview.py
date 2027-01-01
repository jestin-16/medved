#!/usr/bin/env python3
"""Development-only preview harness for MEDVED interactive widgets (MBBS-035..038).

Serves the real esbuild-compiled ESM bundles alongside synthetic non-clinical
SVG diagrams and microscopy-like test patterns on loopback (127.0.0.1) only.
Never wired into config/urls.py or production routes.

Usage:
    python3 tests/preview/widget_preview.py --port 8765
Stop with Ctrl+C.
"""

import argparse
import html
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
STATIC_DIR = ROOT / "learning" / "static" / "learning"


def _spotter_svg():
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
  <rect width="800" height="500" fill="#eef6f5"/>
  <rect x="30" y="30" width="740" height="440" rx="22" fill="#fbfdfc" stroke="#00766a" stroke-width="3"/>
  <text x="56" y="68" font-family="system-ui,sans-serif" font-size="18" fill="#516875" font-weight="700">SYNTHETIC NON-CLINICAL SCHEMATIC (DEMO)</text>
  <!-- Four distinct geometric regions matching hotspot coords -->
  <ellipse cx="224" cy="190" rx="90" ry="62" fill="#d9efe9" stroke="#00766a" stroke-width="3"/>
  <text x="224" y="236" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#102f41">Oval region</text>
  <rect x="460" y="128" width="170" height="124" rx="18" fill="#e5edf7" stroke="#2c5f94" stroke-width="3"/>
  <text x="545" y="236" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#102f41">Rect region</text>
  <polygon points="224,292 314,412 134,412" fill="#f7ece0" stroke="#9a5c22" stroke-width="3"/>
  <text x="224" y="402" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#102f41">Triangle region</text>
  <circle cx="545" cy="356" r="64" fill="#efe4f2" stroke="#6d3a7d" stroke-width="3"/>
  <text x="545" y="404" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#102f41">Circle region</text>
</svg>""".encode("utf-8")


def _slide_svg(variant: str, high_res: bool):
    w, h = (1600, 1000) if high_res else (640, 400)
    bg = "#f8f0f6" if variant == "normal" else "#f1f0fa"
    accent = "#9c4e7e" if variant == "normal" else "#4b55a8"
    label = (
        f"SYNTHETIC SLIDE {'HIGH-RES' if high_res else 'PREVIEW'} · PATTERN {variant.upper()}"
    )
    cells = []
    step = 110 if variant == "normal" else 88
    cols = 12 if variant == "normal" else 14
    rows = 7 if variant == "normal" else 9
    for r in range(rows):
        for c in range(cols):
            cx = 90 + c * step + ((r % 2) * 28 if variant != "normal" else 0)
            cy = 120 + r * step
            rad = 26 if variant == "normal" else 19 + ((r + c) % 4) * 5
            if cx > 1520 or cy > 930:
                continue
            cells.append(
                f'<ellipse cx="{cx}" cy="{cy}" rx="{rad}" ry="{int(rad * 0.78)}" '
                f'fill="{accent}" fill-opacity="0.18" stroke="{accent}" stroke-width="2"/>'
            )
            if high_res:
                cells.append(
                    f'<circle cx="{cx + 3}" cy="{cy - 2}" r="{max(4, rad // 3)}" '
                    f'fill="{accent}" fill-opacity="0.55"/>'
                )
    detail_note = (
        "Fine internal ring detail visible (high-resolution asset loaded)."
        if high_res
        else "Low-resolution preview — zoom past 150% or click Load high-res."
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" width="{w}" height="{h}">
  <rect width="1600" height="1000" fill="{bg}"/>
  {''.join(cells)}
  <rect x="28" y="24" width="1544" height="58" rx="10" fill="#ffffff" fill-opacity="0.92" stroke="{accent}" stroke-width="2"/>
  <text x="48" y="61" font-family="system-ui,sans-serif" font-size="26" font-weight="700" fill="#102f41">{html.escape(label)} — {html.escape(detail_note)}</text>
</svg>"""
    return svg.encode("utf-8")


INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MEDVED Interactive Widgets Preview (Dev Only)</title>
  <link rel="stylesheet" href="/static/learning/site.css">
  <link rel="stylesheet" href="/static/learning/widgets.css">
  <style>
    .preview-shell { width: min(1080px, 92%); margin: 0 auto; padding: 28px 0 60px; display: grid; gap: 28px; }
    .preview-banner { padding: 12px 16px; border-radius: 12px; border: 1px solid #c8e4e0; background: #eff9f5; font-size: 0.92rem; }
    .preview-nav { display: flex; flex-wrap: wrap; gap: 10px; }
    .preview-nav a { padding: 8px 14px; border-radius: 9px; border: 1px solid var(--line); background: #fff; font-size: 0.9rem; }
    .preview-section { display: grid; gap: 10px; scroll-margin-top: 16px; }
    .preview-section h2 { margin: 0; font-size: 1.35rem; letter-spacing: -0.02em; }
  </style>
</head>
<body>
  <header>
    <nav>
      <div class="brand">MEDVED · Widget Preview</div>
      <span class="kicker">Dev-only · Synthetic Fixtures</span>
    </nav>
  </header>
  <main class="preview-shell">
    <div class="preview-banner">
      <strong>Synthetic preview harness (not wired into production routes).</strong>
      All diagrams, curves, pathways, and slide patterns below are locally generated non-clinical demonstrations for technical verification and UI review.
    </div>
    <div class="preview-nav">
      <a href="#spotter-section">Spotter (MBBS-035)</a>
      <a href="#charts-section">Charts (MBBS-036)</a>
      <a href="#pathway-section">Pathway (MBBS-038)</a>
      <a href="#microscopy-section">Microscopy (MBBS-037)</a>
      <a href="#calculators-section">Calculators (MBBS-039)</a>
    </div>

    <section id="spotter-section" class="preview-section">
      <h2>1. 2D Annotated Image Spotter (MBBS-035)</h2>
      <div id="spotter-root"></div>
    </section>

    <section id="charts-section" class="preview-section">
      <h2>2. Interactive Demonstration Charts (MBBS-036)</h2>
      <div id="charts-root"></div>
    </section>

    <section id="pathway-section" class="preview-section">
      <h2>3. Interactive Pathway Explorer (MBBS-038)</h2>
      <div id="pathway-root"></div>
    </section>

    <section id="microscopy-section" class="preview-section">
      <h2>4. Virtual Microscopy Viewer (MBBS-037)</h2>
      <div id="microscopy-root"></div>
    </section>
    <section id="calculators-section" class="preview-section">
      <h2>5. Plotting and calculations (MBBS-039)</h2>
      <div id="calculators-root"></div>
    </section>
  </main>

  <script type="module">
    import { mountSpotter } from '/static/learning/spotter.bundle.js';
    import { mountPhysiologyChart } from '/static/learning/charts.bundle.js';
    import { mountPathway } from '/static/learning/pathway.bundle.js';
    import { mountMicroscopy } from '/static/learning/microscopy.bundle.js';

    import { mountCalculators } from '/static/learning/calculators.bundle.js';

    window.__widgets = {
      calculators: mountCalculators(document.getElementById('calculators-root')),
      spotter: mountSpotter(document.getElementById('spotter-root'), {
        title: 'Synthetic region identification (quiz mode)',
        prompt: 'Objective: Identify Region I (upper-left oval) using the diagram or accessible marker list.',
        imageUrl: '/fixtures/spotter.svg',
        alt: 'Synthetic four-region geometric schematic with numbered targets',
        mode: 'quiz',
        targetIndex: 0,
        hotspots: [
          { id: 'r1', label: 'Region I', clue: 'upper-left', x: 28, y: 38, hint: 'Look at the upper-left oval.', explanation: 'Synthetic upper-left oval confirmed.' },
          { id: 'r2', label: 'Region II', clue: 'upper-right', x: 68, y: 38, hint: 'That is the upper-right rectangle.', explanation: 'Synthetic upper-right rectangle.' },
          { id: 'r3', label: 'Region III', clue: 'lower-left', x: 28, y: 74, hint: 'That is the lower-left triangle.', explanation: 'Synthetic lower-left triangle.' },
          { id: 'r4', label: 'Region IV', clue: 'lower-right', x: 68, y: 71, hint: 'That is the lower-right circle.', explanation: 'Synthetic lower-right circle.' },
        ],
      }),
      charts: mountPhysiologyChart(document.getElementById('charts-root'), {
        title: 'Synthetic sigmoidal demonstration curve',
        mode: 'sigmoid',
        question: {
          prompt: 'Formative check: When midpoint P50 increases in this mathematical curve, which way does the curve shift?',
          options: [
            { label: 'Shifts right (lower Y at fixed X)', correct: true, feedback: 'Correct: increasing P50 shifts the Hill curve rightward.' },
            { label: 'Shifts left (higher Y at fixed X)', correct: false, feedback: 'Try moving the P50 slider upward and compare with the dashed baseline.' },
            { label: 'No change', correct: false, feedback: 'Adjust the P50 slider to observe the horizontal shift.' },
          ],
        },
      }),
      pathway: mountPathway(document.getElementById('pathway-root'), {
        title: 'Synthetic 4-step demonstration pathway (with cycle)',
        nodes: [
          { id: 'n1', label: 'Input Substrate Alpha', x: 100, y: 80, enzyme: 'Demo Synthase A', cofactors: 'Cofactor X', disease: 'Synthetic overlay example', note: 'Starting synthetic node.' },
          { id: 'n2', label: 'Intermediate Beta', x: 280, y: 80, enzyme: 'Demo Kinase B', cofactors: 'ATP (demo)', note: 'Second illustrative step.' },
          { id: 'n3', label: 'Complex Gamma', x: 460, y: 80, enzyme: 'Demo Lyase C', note: 'Third illustrative step.' },
          { id: 'n4', label: 'Output Delta', x: 640, y: 80, enzyme: 'Demo Recyclase D', note: 'Feeds back to Input Substrate Alpha in this cyclic demo.' },
        ],
        edges: [
          { from: 'n1', to: 'n2', label: 'step 1' },
          { from: 'n2', to: 'n3', label: 'step 2' },
          { from: 'n3', to: 'n4', label: 'step 3' },
          { from: 'n4', to: 'n1', label: 'recycle' },
          { from: 'n2', to: 'missing', label: 'ignored' },
        ],
      }),
      microscopy: mountMicroscopy(document.getElementById('microscopy-root'), {
        primarySlide: {
          title: 'Synthetic Pattern A (Baseline)',
          lowResUrl: '/fixtures/slide-a-low.svg',
          highResUrl: '/fixtures/slide-a-high.svg',
          alt: 'Synthetic regular elliptical pattern A',
          summary: 'Uniform spacing across grid',
          hotspots: [
            { id: 'p1', label: 'Regular cluster', x: 30, y: 40, explanation: 'Synthetic baseline marker 1.' },
            { id: 'p2', label: 'Edge zone', x: 74, y: 65, explanation: 'Synthetic baseline marker 2.' },
          ],
        },
        comparisonSlide: {
          title: 'Synthetic Pattern B (Variant)',
          lowResUrl: '/fixtures/slide-b-low.svg',
          highResUrl: '/fixtures/slide-b-high.svg',
          alt: 'Synthetic denser staggered elliptical pattern B',
          summary: 'Denser staggered spacing for visual comparison demo',
          hotspots: [
            { id: 'q1', label: 'Dense cluster', x: 45, y: 48, explanation: 'Synthetic comparison marker.' },
          ],
        },
      }),
    };
  </script>
</body>
</html>
"""


class PreviewHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def _send(self, code, body, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            self._send(200, INDEX_HTML.encode("utf-8"), "text/html; charset=utf-8")
            return
        if path == "/fixtures/spotter.svg":
            self._send(200, _spotter_svg(), "image/svg+xml")
            return
        if path == "/fixtures/slide-a-low.svg":
            self._send(200, _slide_svg("normal", False), "image/svg+xml")
            return
        if path == "/fixtures/slide-a-high.svg":
            self._send(200, _slide_svg("normal", True), "image/svg+xml")
            return
        if path == "/fixtures/slide-b-low.svg":
            self._send(200, _slide_svg("variant", False), "image/svg+xml")
            return
        if path == "/fixtures/slide-b-high.svg":
            self._send(200, _slide_svg("variant", True), "image/svg+xml")
            return
        if path.startswith("/static/learning/"):
            rel = path[len("/static/learning/"):]
            target = (STATIC_DIR / rel).resolve()
            if STATIC_DIR.resolve() in target.parents and target.is_file():
                ctype = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
                if target.suffix == ".js":
                    ctype = "application/javascript"
                self._send(200, target.read_bytes(), ctype)
                return
        self._send(404, b"Not found", "text/plain")


def main():
    parser = argparse.ArgumentParser(description="Dev-only MEDVED widget preview server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), PreviewHandler)
    print(f"MEDVED widget preview running at http://{args.host}:{args.port}/ (Ctrl+C to stop)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
