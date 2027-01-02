"""Offline validator for glTF 2.0 binary (.glb) organ assets and crosswalk CSVs.

Uses only the Python standard library so it works offline without installing
extra geometry packages or touching the database.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

GLB_MAGIC = 0x46546C67  # "glTF"
GLB_CHUNK_JSON = 0x4E4F534A  # "JSON"
GLB_CHUNK_BIN = 0x004E4942  # "BIN\0"


@dataclass
class ValidationReport:
    """Structured result of inspecting a GLB, crosswalk, and optional manifest."""

    glb_path: str
    crosswalk_path: str | None = None
    manifest_path: str | None = None
    file_size_bytes: int = 0
    local_sha256: str = ""
    expected_sha256: str | None = None
    expected_sha256_match: bool | None = None
    upstream_manifest_status: str = "not_provided"
    upstream_manifest_sha256: str | None = None
    upstream_manifest_size: int | None = None
    upstream_manifest_location: str | None = None
    glb_version: int | None = None
    asset_metadata: dict[str, Any] = field(default_factory=dict)
    scene_count: int = 0
    node_count: int = 0
    mesh_count: int = 0
    material_count: int = 0
    texture_count: int = 0
    image_count: int = 0
    vertex_count: int = 0
    triangle_count: int = 0
    extensions_used: list[str] = field(default_factory=list)
    extensions_required: list[str] = field(default_factory=list)
    external_uris: list[str] = field(default_factory=list)
    bounds_min: list[float] | None = None
    bounds_max: list[float] | None = None
    nodes: list[dict[str, Any]] = field(default_factory=list)
    crosswalk_rows: int = 0
    duplicate_node_names: list[str] = field(default_factory=list)
    duplicate_crosswalk_names: list[str] = field(default_factory=list)
    missing_ontology_nodes: list[str] = field(default_factory=list)
    unmapped_mesh_nodes: list[str] = field(default_factory=list)
    group_node_crosswalk_matches: list[str] = field(default_factory=list)
    orphan_crosswalk_nodes: list[str] = field(default_factory=list)
    mismatched_ontology_ids: dict[str, dict[str, str | None]] = field(
        default_factory=dict
    )
    missing_required_nodes: list[str] = field(default_factory=list)
    mismatched_required_ids: dict[str, dict[str, str | None]] = field(
        default_factory=dict
    )
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def ok(self, *, strict: bool = False) -> bool:
        if self.errors:
            return False
        if strict and self.warnings:
            return False
        return True

    def to_dict(self, *, strict: bool = False) -> dict[str, Any]:
        return {
            "ok": self.ok(strict=strict),
            "strict": strict,
            "glb_path": self.glb_path,
            "crosswalk_path": self.crosswalk_path,
            "manifest_path": self.manifest_path,
            "file_size_bytes": self.file_size_bytes,
            "local_sha256": self.local_sha256,
            "expected_sha256": self.expected_sha256,
            "expected_sha256_match": self.expected_sha256_match,
            "upstream_manifest_status": self.upstream_manifest_status,
            "upstream_manifest_sha256": self.upstream_manifest_sha256,
            "upstream_manifest_size": self.upstream_manifest_size,
            "upstream_manifest_location": self.upstream_manifest_location,
            "glb_version": self.glb_version,
            "asset_metadata": self.asset_metadata,
            "scene_count": self.scene_count,
            "node_count": self.node_count,
            "mesh_count": self.mesh_count,
            "material_count": self.material_count,
            "texture_count": self.texture_count,
            "image_count": self.image_count,
            "vertex_count": self.vertex_count,
            "triangle_count": self.triangle_count,
            "extensions_used": self.extensions_used,
            "extensions_required": self.extensions_required,
            "external_uris": self.external_uris,
            "bounds_min": self.bounds_min,
            "bounds_max": self.bounds_max,
            "nodes": self.nodes,
            "crosswalk_rows": self.crosswalk_rows,
            "duplicate_node_names": self.duplicate_node_names,
            "duplicate_crosswalk_names": self.duplicate_crosswalk_names,
            "missing_ontology_nodes": self.missing_ontology_nodes,
            "unmapped_mesh_nodes": self.unmapped_mesh_nodes,
            "group_node_crosswalk_matches": self.group_node_crosswalk_matches,
            "orphan_crosswalk_nodes": self.orphan_crosswalk_nodes,
            "mismatched_ontology_ids": self.mismatched_ontology_ids,
            "missing_required_nodes": self.missing_required_nodes,
            "mismatched_required_ids": self.mismatched_required_ids,
            "errors": self.errors,
            "warnings": self.warnings,
        }


def _sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _parse_glb_chunks(data: bytes) -> tuple[int, dict[str, Any], int | None, list[str]]:
    errors: list[str] = []
    if len(data) < 20:
        raise ValueError("GLB file is truncated (smaller than 20-byte header + chunk).")

    magic, version, declared_length = struct.unpack_from("<III", data, 0)
    if magic != GLB_MAGIC:
        raise ValueError(f"Invalid GLB magic: 0x{magic:08x} (expected 0x{GLB_MAGIC:08x}).")
    if version != 2:
        raise ValueError(f"Unsupported glTF binary version: {version} (expected 2).")
    if declared_length != len(data):
        errors.append(
            f"GLB header length {declared_length} does not match file size {len(data)}."
        )

    offset = 12
    json_payload: dict[str, Any] | None = None
    bin_length: int | None = None
    while offset < len(data):
        if offset + 8 > len(data):
            errors.append(f"Truncated GLB chunk header at byte offset {offset}.")
            break
        chunk_len, chunk_type = struct.unpack_from("<II", data, offset)
        offset += 8
        if offset + chunk_len > len(data):
            errors.append(
                f"GLB chunk (type 0x{chunk_type:08x}) extends past EOF "
                f"({offset + chunk_len} > {len(data)})."
            )
            break
        chunk_bytes = data[offset : offset + chunk_len]
        offset += chunk_len
        if chunk_type == GLB_CHUNK_JSON and json_payload is None:
            try:
                json_payload = json.loads(chunk_bytes.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise ValueError(f"Invalid GLB JSON chunk: {exc}") from exc
        elif chunk_type == GLB_CHUNK_BIN and bin_length is None:
            bin_length = chunk_len

    if json_payload is None or not isinstance(json_payload, dict):
        raise ValueError("GLB file is missing a valid JSON object chunk.")
    return version, json_payload, bin_length, errors


def _union_bounds(
    cur_min: list[float] | None,
    cur_max: list[float] | None,
    p_min: list[float] | None,
    p_max: list[float] | None,
) -> tuple[list[float] | None, list[float] | None]:
    if not p_min or not p_max or len(p_min) < 3 or len(p_max) < 3:
        return cur_min, cur_max
    if cur_min is None or cur_max is None:
        return list(p_min[:3]), list(p_max[:3])
    return (
        [min(cur_min[i], p_min[i]) for i in range(3)],
        [max(cur_max[i], p_max[i]) for i in range(3)],
    )


def _check_manifest(
    report: ValidationReport,
    manifest_path: Path,
    glb_name: str,
) -> None:
    if not manifest_path.is_file():
        report.errors.append(f"Manifest file not found: {manifest_path}")
        report.upstream_manifest_status = "error"
        return
    try:
        text = manifest_path.read_text(encoding="utf-8-sig")
        rows = list(csv.DictReader(io.StringIO(text)))
    except OSError as exc:
        report.errors.append(f"Unable to read manifest {manifest_path}: {exc}")
        report.upstream_manifest_status = "error"
        return

    match_row = None
    for row in rows:
        path_val = (row.get("path") or "").strip()
        if path_val == glb_name or Path(path_val).name == glb_name:
            match_row = row
            break
    if match_row is None:
        report.warnings.append(
            f"Manifest {manifest_path.name} has no row matching {glb_name!r}."
        )
        report.upstream_manifest_status = "entry_missing"
        return

    expected_sha = (match_row.get("sha256") or "").strip().lower()
    raw_size = (match_row.get("size") or "").strip()
    report.upstream_manifest_sha256 = expected_sha or None
    report.upstream_manifest_size = int(raw_size) if raw_size.isdecimal() else None
    report.upstream_manifest_location = (match_row.get("location") or "").strip() or None

    sha_ok = bool(expected_sha) and expected_sha == report.local_sha256
    size_ok = (
        report.upstream_manifest_size is None
        or report.upstream_manifest_size == report.file_size_bytes
    )
    if sha_ok and size_ok:
        report.upstream_manifest_status = "matched"
    else:
        report.upstream_manifest_status = "mismatch"
        if expected_sha and expected_sha != report.local_sha256:
            report.errors.append(
                f"Upstream manifest SHA-256 mismatch for {glb_name}: "
                f"manifest={expected_sha}, local={report.local_sha256}."
            )
        if not size_ok:
            report.errors.append(
                f"Upstream manifest size mismatch for {glb_name}: "
                f"manifest={report.upstream_manifest_size}, local={report.file_size_bytes}."
            )


def _load_crosswalk(
    crosswalk_path: Path, report: ValidationReport
) -> dict[str, tuple[str, str]]:
    """Return {node_name: (ontology_id, label)} and record duplicates/errors."""
    if not crosswalk_path.is_file():
        report.errors.append(f"Crosswalk file not found: {crosswalk_path}")
        return {}
    try:
        text = crosswalk_path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        report.errors.append(f"Unable to read crosswalk {crosswalk_path}: {exc}")
        return {}

    reader = csv.DictReader(io.StringIO(text))
    fieldnames = set(reader.fieldnames or [])
    required_cols = {"node_name", "OntologyID"}
    missing_cols = sorted(required_cols - fieldnames)
    if missing_cols:
        report.errors.append(
            f"Crosswalk is missing required columns: {', '.join(missing_cols)}."
        )
        return {}

    mapping: dict[str, tuple[str, str]] = {}
    seen_duplicates: set[str] = set()
    rows = list(reader)
    report.crosswalk_rows = len(rows)
    for idx, row in enumerate(rows, start=2):
        node_name = (row.get("node_name") or "").strip()
        ontology_id = (row.get("OntologyID") or "").strip()
        label = (row.get("label") or "").strip()
        if not node_name:
            report.errors.append(f"Crosswalk row {idx} has an empty node_name.")
            continue
        if node_name in mapping:
            seen_duplicates.add(node_name)
            report.errors.append(
                f"Duplicate crosswalk node_name {node_name!r} at row {idx}."
            )
            continue
        if not ontology_id:
            report.errors.append(
                f"Crosswalk row {idx} ({node_name!r}) has an empty OntologyID."
            )
        mapping[node_name] = (ontology_id, label)
    report.duplicate_crosswalk_names = sorted(seen_duplicates)
    return mapping


def validate_organ_asset(
    glb_path: str | Path,
    *,
    crosswalk_path: str | Path | None = None,
    manifest_path: str | Path | None = None,
    expected_sha256: str | None = None,
    required_nodes: dict[str, str] | None = None,
    auxiliary_nodes: set[str] | None = None,
) -> ValidationReport:
    """Inspect a GLB organ model and verify metadata against crosswalk/manifest."""
    glb_file = Path(glb_path)
    report = ValidationReport(
        glb_path=str(glb_file),
        crosswalk_path=str(crosswalk_path) if crosswalk_path else None,
        manifest_path=str(manifest_path) if manifest_path else None,
        expected_sha256=expected_sha256.strip().lower() if expected_sha256 else None,
    )

    if not glb_file.is_file():
        report.errors.append(f"GLB file not found: {glb_file}")
        return report

    raw = glb_file.read_bytes()
    report.file_size_bytes = len(raw)
    report.local_sha256 = _sha256_hex(raw)

    if report.expected_sha256:
        report.expected_sha256_match = report.local_sha256 == report.expected_sha256
        if not report.expected_sha256_match:
            report.errors.append(
                f"Expected SHA-256 mismatch: expected={report.expected_sha256}, "
                f"local={report.local_sha256}."
            )

    if manifest_path:
        _check_manifest(report, Path(manifest_path), glb_file.name)

    try:
        version, gltf, bin_len, chunk_errors = _parse_glb_chunks(raw)
    except ValueError as exc:
        report.errors.append(str(exc))
        return report

    report.glb_version = version
    report.errors.extend(chunk_errors)
    report.asset_metadata = gltf.get("asset") if isinstance(gltf.get("asset"), dict) else {}
    scenes = gltf.get("scenes") or []
    nodes = gltf.get("nodes") or []
    meshes = gltf.get("meshes") or []
    materials = gltf.get("materials") or []
    textures = gltf.get("textures") or []
    images = gltf.get("images") or []
    accessors = gltf.get("accessors") or []
    buffers = gltf.get("buffers") or []

    report.scene_count = len(scenes)
    report.node_count = len(nodes)
    report.mesh_count = len(meshes)
    report.material_count = len(materials)
    report.texture_count = len(textures)
    report.image_count = len(images)
    report.extensions_used = list(gltf.get("extensionsUsed") or [])
    report.extensions_required = list(gltf.get("extensionsRequired") or [])

    if report.extensions_required:
        report.warnings.append(
            "GLB requires glTF extensions: " + ", ".join(report.extensions_required)
        )

    for collection_name, items in (("buffer", buffers), ("image", images)):
        for idx, item in enumerate(items):
            if not isinstance(item, dict):
                continue
            uri = item.get("uri")
            if uri:
                if str(uri).startswith("data:"):
                    report.warnings.append(
                        f"Embedded data URI found in {collection_name}[{idx}]."
                    )
                else:
                    report.external_uris.append(f"{collection_name}[{idx}]:{uri}")
    if report.external_uris:
        report.errors.append(
            "GLB references external URIs (not self-contained for offline use): "
            + ", ".join(report.external_uris)
        )

    if bin_len is not None and buffers:
        declared_buf = buffers[0].get("byteLength", 0)
        if isinstance(declared_buf, int) and declared_buf > bin_len:
            report.errors.append(
                f"Buffer[0] byteLength ({declared_buf}) exceeds BIN chunk size ({bin_len})."
            )

    if report.mesh_count == 0:
        report.errors.append("GLB contains zero meshes.")

    for mesh in meshes:
        for prim in mesh.get("primitives") or []:
            attrs = prim.get("attributes") or {}
            pos_idx = attrs.get("POSITION")
            if isinstance(pos_idx, int) and 0 <= pos_idx < len(accessors):
                acc = accessors[pos_idx]
                report.vertex_count += int(acc.get("count") or 0)
                report.bounds_min, report.bounds_max = _union_bounds(
                    report.bounds_min,
                    report.bounds_max,
                    acc.get("min"),
                    acc.get("max"),
                )
            idx_idx = prim.get("indices")
            if isinstance(idx_idx, int) and 0 <= idx_idx < len(accessors):
                report.triangle_count += int(accessors[idx_idx].get("count") or 0) // 3
            elif isinstance(pos_idx, int) and 0 <= pos_idx < len(accessors):
                report.triangle_count += int(accessors[pos_idx].get("count") or 0) // 3

    seen_names: set[str] = set()
    dup_names: set[str] = set()
    mesh_node_ids: dict[str, str | None] = {}
    for idx, node in enumerate(nodes):
        if not isinstance(node, dict):
            continue
        name = node.get("name") or ""
        has_mesh = "mesh" in node and node["mesh"] is not None
        extras = node.get("extras") if isinstance(node.get("extras"), dict) else {}
        ont_id = extras.get("ontologyid")
        if ont_id is not None:
            ont_id = str(ont_id).strip()
        transforms = {
            k: node[k]
            for k in ("translation", "rotation", "scale", "matrix")
            if k in node
        }
        node_bounds = None
        if has_mesh and isinstance(node["mesh"], int) and 0 <= node["mesh"] < len(meshes):
            m = meshes[node["mesh"]]
            n_min: list[float] | None = None
            n_max: list[float] | None = None
            for prim in m.get("primitives") or []:
                pos_idx = (prim.get("attributes") or {}).get("POSITION")
                if isinstance(pos_idx, int) and 0 <= pos_idx < len(accessors):
                    acc = accessors[pos_idx]
                    n_min, n_max = _union_bounds(
                        n_min, n_max, acc.get("min"), acc.get("max")
                    )
            if n_min is not None and n_max is not None:
                node_bounds = {"min": n_min, "max": n_max}

        report.nodes.append(
            {
                "index": idx,
                "name": name,
                "has_mesh": has_mesh,
                "mesh_index": node.get("mesh") if has_mesh else None,
                "ontologyid": ont_id or None,
                "transforms": transforms,
                "bounds": node_bounds,
            }
        )
        if name:
            if name in seen_names:
                dup_names.add(name)
            seen_names.add(name)
        elif has_mesh:
            report.errors.append(f"Mesh node at index {idx} has an empty name.")
        if has_mesh and name:
            if name not in mesh_node_ids:
                mesh_node_ids[name] = ont_id or None
            if not ont_id:
                report.missing_ontology_nodes.append(name)

    report.duplicate_node_names = sorted(dup_names)
    if report.duplicate_node_names:
        report.errors.append(
            "Duplicate node names found in GLB: "
            + ", ".join(report.duplicate_node_names)
        )
    if report.missing_ontology_nodes:
        report.warnings.append(
            "Mesh nodes missing extras.ontologyid: "
            + ", ".join(sorted(report.missing_ontology_nodes))
        )

    crosswalk_map: dict[str, tuple[str, str]] = {}
    if crosswalk_path:
        crosswalk_map = _load_crosswalk(Path(crosswalk_path), report)
        cw_names = set(crosswalk_map)
        glb_mesh_names = set(mesh_node_ids)
        glb_group_names = {
            n["name"] for n in report.nodes if n["name"] and not n["has_mesh"]
        }
        report.unmapped_mesh_nodes = sorted(glb_mesh_names - cw_names)
        report.group_node_crosswalk_matches = sorted(
            (cw_names & glb_group_names) - glb_mesh_names
        )
        report.orphan_crosswalk_nodes = sorted(
            cw_names - glb_mesh_names - glb_group_names
        )
        if report.unmapped_mesh_nodes:
            report.warnings.append(
                "Mesh nodes missing from crosswalk: "
                + ", ".join(report.unmapped_mesh_nodes)
            )
        if report.orphan_crosswalk_nodes:
            report.warnings.append(
                "Crosswalk entries with no matching mesh node in GLB: "
                + ", ".join(report.orphan_crosswalk_nodes)
            )
        for name in sorted(glb_mesh_names & cw_names):
            glb_id = mesh_node_ids.get(name)
            cw_id = crosswalk_map[name][0] or None
            if glb_id != cw_id:
                report.mismatched_ontology_ids[name] = {
                    "glb": glb_id,
                    "crosswalk": cw_id,
                }
        if report.mismatched_ontology_ids:
            report.errors.append(
                "Ontology ID mismatches between GLB and crosswalk: "
                + ", ".join(
                    f"{k} (glb={v['glb']!r}, crosswalk={v['crosswalk']!r})"
                    for k, v in sorted(report.mismatched_ontology_ids.items())
                )
            )

    if required_nodes:
        for req_name, req_id in required_nodes.items():
            if req_name not in mesh_node_ids:
                report.missing_required_nodes.append(req_name)
                continue
            glb_id = mesh_node_ids.get(req_name)
            cw_id = crosswalk_map[req_name][0] if req_name in crosswalk_map else None
            if glb_id != req_id or (crosswalk_path and cw_id != req_id):
                report.mismatched_required_ids[req_name] = {
                    "expected": req_id,
                    "glb": glb_id,
                    "crosswalk": cw_id if crosswalk_path else None,
                }
        if report.missing_required_nodes:
            report.errors.append(
                "Required mesh nodes missing from GLB: "
                + ", ".join(sorted(report.missing_required_nodes))
            )
        if report.mismatched_required_ids:
            report.errors.append(
                "Required ontology ID mismatches: "
                + ", ".join(
                    f"{k} (expected={v['expected']!r}, glb={v['glb']!r}, crosswalk={v['crosswalk']!r})"
                    for k, v in sorted(report.mismatched_required_ids.items())
                )
            )

    if auxiliary_nodes:
        missing_aux = sorted(auxiliary_nodes - set(mesh_node_ids))
        if missing_aux:
            report.errors.append(
                "Configured auxiliary mesh nodes missing from GLB: "
                + ", ".join(missing_aux)
            )

    return report
