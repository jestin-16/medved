# 09 — 3D, Simulation & Interactive Content Strategy

> Complete asset inventory with licences, effort, and dependencies: [ASSET_REQUIREMENTS.csv](ASSET_REQUIREMENTS.csv) (24 asset packages).

## 1. Evidence-Based Modality Distribution (All 2,947 Competencies)

Do **NOT** force 3D onto every competency! Our mapping across all 2,947 rows establishes:

| Modality Fit | Count | % | Primary Subjects |
|---|---:|---:|---|
| **High 3D suitability** | **308** | 10.5% | `AN` (bulk), `OR`, `SU`, `OP`, `OG`, `RD` planes |
| **Medium 3D suitability** | **374** | 12.7% | Selected `AN`/`EM`, `OR`, `EN`, `DE`, `OG`, `SU` |
| **Low / No 3D suitability** | **2,265** | **76.9%** | `PY`, `BI`, `PH`, `PA`, `MI`, `FM`, `CM`, `IM`, `PE`, `PS`, `DR`, `PM`, `AS`, `RT` |
| **High simulation suitability** | **955** | 32.4% | `IM`, `PE`, `SU`, `OG`, `CT`, `PS`, `DR`, `OR`, `AS`, `AETCOM` |
| **High quiz suitability** | **2,512** | 85.2% | Retrieval practice across nearly all `K`/`KH`/`SH` competencies |

## 2. Extending Existing Three.js Capabilities (`frontend/`)

1. **Clipping-Plane Slicer (`frontend/viewer.js`)**:
   - Enable `this.renderer.localClippingEnabled = true` and add `THREE.Plane` controls for **Sagittal, Coronal, Transverse, Transpyloric (`L1`), `T8`, and `T10`**.
   - Add cross-section slider UI in `atlas.js` paired with optional 2D schematic/CT overlay for `AN51.1`, `AN51.2`, `AN44.1`, and `RD`.
   - Maintain a crisp 2D SVG fallback for browsers without WebGL 2.
2. **Part-Level Hotspot & Surface-Marking Quiz (`frontend/atlas.js`)**:
   - Reuse existing raycasting (`ray.intersectObjects(this.model.children)`) to quiz *"Click the right main bronchus / McBurney's point / left anterior descending region"*.
   - Keep touch target tolerance generous on mobile (≥44 px equivalent screen radius).
3. **Osteology Orientation Mode**:
   - Present rotated bone (`skull`, `pelvis`, `femur`, `hand`) and ask learner to identify L/R side and align Anterior/Superior facing correctly before revealing feedback.
4. **Additional Verified GLBs (HuBMAP HRA-KG pattern)**:
   - Already proven with `VH_F_Uterus.glb` (889 KB, CC BY 4.0, ontology-ID check in `frontend/organ.js`).
   - Next candidates: female ovary, placenta, female pelvis (inspect each object's licence, coordinate frame, and citation individually — **never bulk-import unverified repos like Z-Anatomy**).
   - Resolve the `v1.2` citation mismatch noted in `docs/KERALA_CURRICULUM.md` before upgrading the uterus asset.
5. **Performance & Compression**:
   - Keep lazy per-system `.bin.gz` loading (`loadPacket` in `viewer.js`), add byte-budget monitoring (warn before caching `muscular.bin.gz` 11 MB on mobile), cap `devicePixelRatio` at `2` (already done!), dispose geometries/materials cleanly (already done!), keep static WebP posters/thumbs for every new model.

## 3. Lightweight Non-3D Interactive Engines (Zero Heavy SPA Frameworks)

All compiled by existing `esbuild` pipeline into standalone page-scoped bundles:

1. **`frontend/spotter.js` — 2D Annotated Image Viewer & OSPE Spotter**: Pan/zoom Canvas/SVG with toggleable pin JSON, reveal/quiz modes, side-by-side normal-vs-pathologic split. Serves **`PA`, `DR`, `RD`, `OP`, `EN`, `DE`, `MI`**.
2. **`frontend/microscopy.js` — Virtual Microscopy Viewer**: Extends `spotter.js` for tiled/progressive high-res WebP slides (`AN25.1`, `AN65–72`, `PA`, `MI` Gram/ZN/stool).
3. **`frontend/charts.js` — Dynamic Physiology & ECG/Spirometry Widgets**: Pure SVG/Canvas parametric renderers with sliders (`Wiggers`, `PV loops`, `O2-Hb curve`, `action potential`, `12-lead ECG grid`, `spirometry/flow-volume loops`). Serves **`PY`, `IM`, `CT`**.
4. **`frontend/pathway.js` — Interactive Metabolic Pathway Map**: Clickable SVG graph JSON (`glycolysis`, `TCA`, `ETC`, `urea cycle`, `heme`, etc.) highlighting rate-limiting enzymes, cofactors, and clinical deficiencies. Serves **`BI`**.
5. **`frontend/calculators.js` — Plotting & Calculation Exercises**: WHO/IAP growth chart (`PE`), partograph (`OG`), pure-tone audiogram (`EN`), 2×2 epi/biostats table (`CM`), burn TBSA/Parkland (`SU`).

## 4. Asset Licensing, De-Identification & Safety Gates

- **Do NOT download or import any asset during planning.**
- Every third-party image, ECG trace, slide, audio clip, or GLB requires an `AssetAttribution` entry confirming:
  - Exact licence (prefer **CC BY 4.0** or **Public Domain**; watch out for **CC BY-SA** / **NC** restrictions on Radiopaedia and Z-Anatomy!).
  - **Zero PHI / faces / patient identifiers** + consent verification (especially Dermatology clinical photos!).
  - **Skin-tone diversity** in Dermatology (`Fitzpatrick III–VI` representation required).
  - **Adult male disclaimer** remains visible whenever BodyParts3D is shown — **never** imply it represents female or pediatric anatomy.
