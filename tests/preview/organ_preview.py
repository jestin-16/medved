#!/usr/bin/env python3
"""Development-only loopback preview harness for MEDVED multi-organ 3D viewer.

Serves the real esbuild-compiled `organ.bundle.js` alongside:
  1. The existing verified read-only `VH_F_Uterus.glb`
  2. A deterministic, original, non-anatomical synthetic GLB fixture
     (`SYNTH_Reference_Assembly.glb`) with different mesh names, ontology IDs,
     and orientation (`rotationDeg: [0, 0, 90]`)
  3. Optional `--eval-dir` mount for locally inspecting permitted external
     evaluation GLBs outside Git, `/static/`, and service-worker caches.

Never wired into `config/urls.py` or production routes.

Usage:
    python3 tests/preview/organ_preview.py --port 8776
    python3 tests/preview/organ_preview.py --port 8776 --eval-dir /tmp/medved-hra-eval
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import mimetypes
import struct
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
STATIC_DIR = ROOT / "learning" / "static" / "learning"
UTERUS_GLB = STATIC_DIR / "models" / "hra" / "VH_F_Uterus.glb"


def _box_mesh_arrays(cx: float, cy: float, cz: float, sx: float, sy: float, sz: float):
    """Return vertices (24x3), normals (24x3), and triangle indices (36) for a box."""
    hx, hy, hz = sx / 2.0, sy / 2.0, sz / 2.0
    faces = [
        # (normal, 4 corners CCW)
        ((0, 0, 1), [(-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]),
        ((0, 0, -1), [(hx, -hy, -hz), (-hx, -hy, -hz), (-hx, hy, -hz), (hx, hy, -hz)]),
        ((1, 0, 0), [(hx, -hy, hz), (hx, -hy, -hz), (hx, hy, -hz), (hx, hy, hz)]),
        ((-1, 0, 0), [(-hx, -hy, -hz), (-hx, -hy, hz), (-hx, hy, hz), (-hx, hy, -hz)]),
        ((0, 1, 0), [(-hx, hy, hz), (hx, hy, hz), (hx, hy, -hz), (-hx, hy, -hz)]),
        ((0, -1, 0), [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, -hy, hz), (-hx, -hy, hz)]),
    ]
    positions = []
    normals = []
    indices = []
    for f_idx, (n, corners) in enumerate(faces):
        base = f_idx * 4
        for x, y, z in corners:
            positions.append((cx + x, cy + y, cz + z))
            normals.append(n)
        indices.extend([base, base + 1, base + 2, base, base + 2, base + 3])
    return positions, normals, indices


def build_synthetic_organ_glb(
    *,
    include_unmapped_collar: bool = True,
    override_ids: dict[str, str] | None = None,
) -> tuple[bytes, bytes]:
    """Build a valid glTF 2.0 binary (.glb) and matching crosswalk CSV in memory.

    Purely non-anatomical stacked geometric blocks demonstrating a second organ
    study with distinct mesh names, synthetic ontology IDs, and orientation.
    """
    parts = [
        ("SYNTH_Base_Block", "SYNTH:0001", "Base block", (0.0, -0.45, 0.0), (0.7, 0.35, 0.5)),
        ("SYNTH_Mid_Column", "SYNTH:0002", "Middle column", (0.0, 0.0, 0.0), (0.45, 0.55, 0.4)),
        ("SYNTH_Top_Cap", "SYNTH:0003", "Top cap", (0.0, 0.48, 0.0), (0.62, 0.32, 0.44)),
    ]
    if include_unmapped_collar:
        parts.append(
            ("SYNTH_Aux_Collar", None, "Auxiliary collar", (0.0, 0.28, 0.0), (0.54, 0.08, 0.46))
        )

    bin_chunks = bytearray()
    buffer_views = []
    accessors = []
    meshes = []
    nodes = []

    def append_bytes(raw: bytes, target: int) -> int:
        while len(bin_chunks) % 4 != 0:
            bin_chunks.append(0)
        offset = len(bin_chunks)
        bin_chunks.extend(raw)
        idx = len(buffer_views)
        buffer_views.append(
            {
                "buffer": 0,
                "byteOffset": offset,
                "byteLength": len(raw),
                "target": target,
            }
        )
        return idx

    for idx, (node_name, ont_id, label, center, size) in enumerate(parts):
        positions, normals, indices = _box_mesh_arrays(*center, *size)
        pos_bytes = b"".join(struct.pack("<fff", *p) for p in positions)
        norm_bytes = b"".join(struct.pack("<fff", *n) for n in normals)
        idx_bytes = b"".join(struct.pack("<H", i) for i in indices)

        bv_pos = append_bytes(pos_bytes, 34962)  # ARRAY_BUFFER
        bv_norm = append_bytes(norm_bytes, 34962)
        bv_idx = append_bytes(idx_bytes, 34963)  # ELEMENT_ARRAY_BUFFER

        mins = [min(p[axis] for p in positions) for axis in range(3)]
        maxs = [max(p[axis] for p in positions) for axis in range(3)]

        acc_pos = len(accessors)
        accessors.append(
            {
                "bufferView": bv_pos,
                "componentType": 5126,  # FLOAT
                "count": len(positions),
                "type": "VEC3",
                "min": mins,
                "max": maxs,
            }
        )
        acc_norm = len(accessors)
        accessors.append(
            {
                "bufferView": bv_norm,
                "componentType": 5126,
                "count": len(normals),
                "type": "VEC3",
            }
        )
        acc_idx = len(accessors)
        accessors.append(
            {
                "bufferView": bv_idx,
                "componentType": 5123,  # UNSIGNED_SHORT
                "count": len(indices),
                "type": "SCALAR",
            }
        )

        meshes.append(
            {
                "name": node_name,
                "primitives": [
                    {
                        "attributes": {"POSITION": acc_pos, "NORMAL": acc_norm},
                        "indices": acc_idx,
                    }
                ],
            }
        )
        effective_id = (
            override_ids.get(node_name, ont_id) if override_ids else ont_id
        )
        extras = {"label": label}
        if effective_id:
            extras["ontologyid"] = effective_id
        nodes.append({"name": node_name, "mesh": idx, "extras": extras})

    gltf = {
        "asset": {"version": "2.0", "generator": "MEDVED synthetic fixture generator"},
        "scene": 0,
        "scenes": [{"nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": meshes,
        "accessors": accessors,
        "bufferViews": buffer_views,
        "buffers": [{"byteLength": len(bin_chunks)}],
    }

    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    while len(json_bytes) % 4 != 0:
        json_bytes += b" "
    while len(bin_chunks) % 4 != 0:
        bin_chunks.append(0)

    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_chunks)
    header = struct.pack("<III", 0x46546C67, 2, total_len)
    json_chunk = struct.pack("<II", len(json_bytes), 0x4E4F534A) + json_bytes
    bin_chunk = struct.pack("<II", len(bin_chunks), 0x004E4942) + bytes(bin_chunks)

    cw_buf = io.StringIO()
    writer = csv.writer(cw_buf)
    writer.writerow(["node_name", "OntologyID", "label"])
    for node_name, ont_id, label, _, _ in parts:
        if ont_id:
            writer.writerow([node_name, ont_id, label])
    return header + json_chunk + bin_chunk, cw_buf.getvalue().encode("utf-8")


SYNTH_GLB, SYNTH_CSV = build_synthetic_organ_glb()

CONFIGS = {
    "uterus": {
        "slug": "uterus",
        "title": "Uterus (verified v1.1)",
        "url": "/fixtures/uterus.glb",
        "rotationDeg": [-60, 0, 0],
        "defaultColor": "#d5827f",
        "selectedColor": "#16a79e",
        "auxiliaryMeshes": ["VH_F_lower_uterine_segment"],
        "structures": [
            {"name": "Body", "node": "VH_F_body_of_uterus", "id": "UBERON:0009853"},
            {"name": "Fundus", "node": "VH_F_fundus_of_uterus", "id": "FMA:17561"},
            {"name": "Cervix", "node": "VH_F_cervix", "id": "UBERON:0000002"},
        ],
    },
    "synthetic": {
        "slug": "synthetic-assembly",
        "title": "Synthetic Fixture (non-anatomical)",
        "url": "/fixtures/synthetic.glb",
        "rotationDeg": [0, 0, 90],
        "defaultColor": "#94a8bd",
        "selectedColor": "#16a79e",
        "auxiliaryMeshes": ["SYNTH_Aux_Collar"],
        "structures": [
            {"name": "Base block", "node": "SYNTH_Base_Block", "id": "SYNTH:0001"},
            {"name": "Middle column", "node": "SYNTH_Mid_Column", "id": "SYNTH:0002"},
            {"name": "Top cap", "node": "SYNTH_Top_Cap", "id": "SYNTH:0003"},
        ],
    },
    "mismatch": {
        "slug": "mismatch-test",
        "title": "Metadata Mismatch Test",
        "url": "/fixtures/synthetic.glb",
        "rotationDeg": [0, 0, 0],
        "auxiliaryMeshes": [],
        "structures": [
            {"name": "Wrong ID", "node": "SYNTH_Base_Block", "id": "SYNTH:9999"},
        ],
    },
    "missing": {
        "slug": "missing-test",
        "title": "Missing Model Test",
        "url": "/fixtures/does-not-exist.glb",
        "rotationDeg": [0, 0, 0],
        "auxiliaryMeshes": [],
        "structures": [
            {"name": "Unavailable", "node": "SYNTH_Base_Block", "id": "SYNTH:0001"},
        ],
    },
}


def build_index_html(eval_entries: list[dict]) -> bytes:
    all_configs = dict(CONFIGS)
    extra_buttons = []
    for item in eval_entries:
        key = item["key"]
        all_configs[key] = item["config"]
        extra_buttons.append(
            f'<button type="button" data-study="{key}">Eval: {item["label"]}</button>'
        )

    configs_json = json.dumps(all_configs)
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MEDVED Multi-Organ 3D Preview (Dev Only)</title>
  <link rel="stylesheet" href="/static/learning/site.css">
  <link rel="stylesheet" href="/static/learning/platform.css">
  <link rel="stylesheet" href="/static/learning/organ.css">
  <style>
    .preview-banner {{ margin: 0 0 18px; padding: 12px 16px; border-radius: 12px; border: 1px solid #c8e4e0; background: #eff9f5; font-size: 14px; }}
    .preview-switcher {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }}
    .preview-switcher button {{ min-height: 44px; padding: 0 14px; border-radius: 999px; border: 1px solid var(--line-strong); background: #fff; color: var(--ink); font-weight: 600; font-size: 14px; cursor: pointer; }}
    .preview-switcher button[aria-pressed="true"] {{ background: var(--accent-selected); border-color: var(--accent-strong); color: var(--accent-ink); }}
    .preview-meta {{ margin-top: 10px; font-size: 13px; color: var(--muted); }}
  </style>
</head>
<body class="page-organ_study">
<main id="main-content" style="max-width:1120px;margin:0 auto;padding:24px 16px 48px;">
  <div class="preview-banner">
    <strong>Development-only multi-organ viewer preview (not wired into production routes).</strong>
    Exercises the compiled <code>organ.bundle.js</code> with the verified Uterus v1.1 asset, an original non-anatomical synthetic fixture (rotated 90° on Z), and fallback error states.
  </div>
  <div class="preview-switcher" role="group" aria-label="Preview study selector">
    <button type="button" data-study="uterus" aria-pressed="true">Uterus v1.1</button>
    <button type="button" data-study="synthetic" aria-pressed="false">Synthetic fixture (non-anatomical)</button>
    <button type="button" data-study="mismatch" aria-pressed="false">Test metadata mismatch</button>
    <button type="button" data-study="missing" aria-pressed="false">Test missing GLB</button>
    {''.join(extra_buttons)}
  </div>
  <h1 id="study-heading">Uterus (verified v1.1)</h1>
  <p class="organ-lead">Switch studies without reloading to verify orientation isolation, mesh cleanup, rapid switching, and accessible fallback handling.</p>
  <div class="organ-study" id="organ-study" data-manual-mount="1">
    <section class="organ-view" aria-label="Interactive organ">
      <canvas id="organ-canvas" tabindex="0" aria-describedby="controls-hint"></canvas>
      <div class="organ-badge"><span></span><b id="current-name" aria-live="polite">Body</b></div>
      <div id="organ-message" role="status" aria-live="polite">Loading 3D model…</div>
      <div class="organ-controls" role="group" aria-label="3D viewer controls">
        <button type="button" id="smaller" disabled aria-label="Zoom out">−</button>
        <button type="button" id="larger" disabled aria-label="Zoom in">+</button>
        <button type="button" id="isolate" disabled aria-pressed="false">Isolate</button>
        <button type="button" id="restore" disabled>Reset view</button>
      </div>
    </section>
    <section class="organ-side">
      <div class="kicker">Preview · Structure guide</div>
      <h2>Choose a region</h2>
      <div class="organ-parts" role="group" aria-label="Regions"></div>
      <p>Use pointer click, keyboard arrows, +/- zoom, <code>I</code> to isolate, <code>R</code> to reset, or <code>[</code>/<code>]</code> to cycle regions.</p>
      <div class="preview-meta" id="preview-metrics" aria-live="polite"></div>
    </section>
  </div>
  <p id="controls-hint">Drag or use arrow keys to rotate. Scroll, pinch or use + and − to zoom.</p>
</main>
<script type="module">
  import {{ mountOrganViewer }} from '/static/learning/organ.bundle.js';
  const configs = {configs_json};
  const root = document.getElementById('organ-study');
  const heading = document.getElementById('study-heading');
  const metrics = document.getElementById('preview-metrics');
  const buttons = Array.from(document.querySelectorAll('.preview-switcher button'));

  const controller = mountOrganViewer(root, configs.uterus);
  window.__organPreview = {{ controller, configs }};

  async function selectStudy(key) {{
    const cfg = configs[key];
    if (!cfg) return;
    heading.textContent = cfg.title;
    for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.study === key));
    const result = await controller.loadStudy(cfg);
    if (result?.cancelled) return;
    const st = controller.getState();
    metrics.textContent = result?.ok
      ? `Loaded ${{cfg.slug}}: ${{st.meshCount}} mesh(es) in ${{result.loadMs}} ms.`
      : `Fallback active (${{st.state}}): ${{result?.error || 'unavailable'}}`;
  }}

  controller.ready.then((r) => {{
    if (r?.ok) metrics.textContent = `Loaded uterus: ${{r.meshCount}} mesh(es) in ${{r.loadMs}} ms.`;
  }});
  for (const b of buttons) b.addEventListener('click', () => selectStudy(b.dataset.study));
</script>
</body>
</html>
"""
    return html.encode("utf-8")


def make_handler(eval_dir: Path | None):
    eval_files: dict[str, Path] = {}
    eval_entries: list[dict] = []
    if eval_dir and eval_dir.is_dir():
        for glb in sorted(eval_dir.rglob("*.glb")):
            rel_key = glb.relative_to(eval_dir).as_posix().replace("/", "__")
            eval_files[rel_key] = glb
            cw = glb.parent / "crosswalk.csv"
            structures = []
            if cw.is_file():
                for row in csv.DictReader(io.StringIO(cw.read_text(encoding="utf-8-sig"))):
                    n = (row.get("node_name") or "").strip()
                    oid = (row.get("OntologyID") or "").strip()
                    lbl = (row.get("label") or n).strip()
                    if n and oid:
                        structures.append({"name": lbl, "node": n, "id": oid})
            if structures:
                eval_entries.append(
                    {
                        "key": f"eval_{len(eval_entries)}",
                        "label": str(glb.relative_to(eval_dir)),
                        "config": {
                            "slug": f"eval-{len(eval_entries)}",
                            "title": f"Evaluation preview: {glb.name} (unverified/not published)",
                            "url": f"/eval/{rel_key}",
                            "rotationDeg": [0, 0, 0],
                            "auxiliaryMeshes": [],
                            "structures": structures,
                        },
                    }
                )

    index_html = build_index_html(eval_entries)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            return

        def _send(self, status: int, body: bytes, ctype: str):
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path = urlparse(self.path).path
            if path in ("/", "/index.html"):
                self._send(200, index_html, "text/html; charset=utf-8")
                return
            if path == "/fixtures/uterus.glb" and UTERUS_GLB.is_file():
                self._send(200, UTERUS_GLB.read_bytes(), "model/gltf-binary")
                return
            if path == "/fixtures/synthetic.glb":
                self._send(200, SYNTH_GLB, "model/gltf-binary")
                return
            if path == "/fixtures/synthetic.csv":
                self._send(200, SYNTH_CSV, "text/csv; charset=utf-8")
                return
            if path.startswith("/eval/"):
                key = path[len("/eval/") :]
                target = eval_files.get(key)
                if target and target.is_file():
                    self._send(200, target.read_bytes(), "model/gltf-binary")
                    return
            if path.startswith("/static/learning/"):
                rel = path[len("/static/learning/") :]
                target = (STATIC_DIR / rel).resolve()
                if STATIC_DIR.resolve() in target.parents and target.is_file():
                    ctype = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
                    if target.suffix == ".js":
                        ctype = "application/javascript"
                    self._send(200, target.read_bytes(), ctype)
                    return
            self._send(404, b"Not found", "text/plain")

    return Handler


def main():
    parser = argparse.ArgumentParser(description="Dev-only MEDVED organ viewer preview")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8776)
    parser.add_argument(
        "--eval-dir",
        type=Path,
        default=None,
        help="Optional local folder outside Git/static with permitted evaluation GLBs.",
    )
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), make_handler(args.eval_dir))
    print(
        f"MEDVED organ viewer preview running at http://{args.host}:{args.port}/ (Ctrl+C to stop)",
        flush=True,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
