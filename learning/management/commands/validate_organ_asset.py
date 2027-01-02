"""Validate a local GLB organ model against its ontology crosswalk and manifest."""

from __future__ import annotations

import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from learning.organ_validator import validate_organ_asset
from learning.organs import ORGAN_STUDIES


class Command(BaseCommand):
    help = (
        "Offline validator for glTF 2.0 binary (.glb) organ assets, ontology "
        "crosswalk CSVs, and optional upstream SHA-256 manifests."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--organ-slug",
            help="Validate a configured study from learning/organs.py (e.g. uterus).",
        )
        parser.add_argument("--glb", help="Path to local .glb file.")
        parser.add_argument("--crosswalk", help="Path to crosswalk CSV file.")
        parser.add_argument(
            "--manifest",
            help="Path to upstream raw.manifest.csv for SHA-256 & size verification.",
        )
        parser.add_argument(
            "--expected-sha256",
            help="Expected SHA-256 hex digest for the GLB file.",
        )
        parser.add_argument(
            "--required-node",
            action="append",
            default=[],
            metavar="NODE=ONTOLOGY_ID",
            help="Require a mesh node and exact ontology ID (repeatable).",
        )
        parser.add_argument(
            "--json",
            action="store_true",
            dest="as_json",
            help="Output structured JSON report.",
        )
        parser.add_argument(
            "--strict",
            action="store_true",
            help="Fail on warnings (such as unmapped mesh nodes) as well as errors.",
        )

    def handle(self, *args, **options):
        required_nodes: dict[str, str] = {}
        auxiliary_nodes: set[str] = set()
        glb_path = options["glb"]
        crosswalk_path = options["crosswalk"]
        expected_sha256 = options["expected_sha256"]

        slug = options.get("organ_slug")
        if slug:
            study = ORGAN_STUDIES.get(slug)
            if not study:
                raise CommandError(f"Unknown organ study slug: {slug!r}")
            static_root = Path(settings.BASE_DIR) / "learning" / "static"
            if not glb_path:
                glb_path = str(static_root / study.model_static_path)
            if not crosswalk_path and study.crosswalk_static_path:
                crosswalk_path = str(static_root / study.crosswalk_static_path)
            if not expected_sha256 and study.expected_glb_sha256:
                expected_sha256 = study.expected_glb_sha256
            for structure in study.structures:
                required_nodes[structure.node_name] = structure.ontology_id
            auxiliary_nodes.update(study.auxiliary_meshes)

        if not glb_path:
            raise CommandError("Provide --glb <path> or --organ-slug <slug>.")

        for spec in options["required_node"]:
            if "=" not in spec:
                raise CommandError(
                    f"Invalid --required-node value {spec!r}; expected NODE=ONTOLOGY_ID."
                )
            node_name, ontology_id = spec.split("=", 1)
            node_name = node_name.strip()
            ontology_id = ontology_id.strip()
            if not node_name or not ontology_id:
                raise CommandError(
                    f"Invalid --required-node value {spec!r}; both name and ID are required."
                )
            required_nodes[node_name] = ontology_id

        report = validate_organ_asset(
            glb_path,
            crosswalk_path=crosswalk_path,
            manifest_path=options["manifest"],
            expected_sha256=expected_sha256,
            required_nodes=required_nodes or None,
            auxiliary_nodes=auxiliary_nodes or None,
        )

        strict = bool(options["strict"])
        ok = report.ok(strict=strict)

        if options["as_json"]:
            self.stdout.write(json.dumps(report.to_dict(strict=strict), indent=2))
        else:
            status = "PASS" if ok else "FAIL"
            self.stdout.write(f"[{status}] {report.glb_path}")
            self.stdout.write(
                f"  size={report.file_size_bytes} bytes  "
                f"local_sha256={report.local_sha256}"
            )
            self.stdout.write(
                f"  upstream_manifest={report.upstream_manifest_status}"
                + (
                    f" (sha256={report.upstream_manifest_sha256})"
                    if report.upstream_manifest_sha256
                    else ""
                )
            )
            self.stdout.write(
                f"  glTF v{report.glb_version}  meshes={report.mesh_count}  "
                f"nodes={report.node_count}  verts={report.vertex_count}  "
                f"tris={report.triangle_count}"
            )
            if report.crosswalk_path:
                self.stdout.write(
                    f"  crosswalk rows={report.crosswalk_rows}  "
                    f"unmapped={report.unmapped_mesh_nodes}  "
                    f"orphans={report.orphan_crosswalk_nodes}"
                )
            for warning in report.warnings:
                self.stdout.write(self.style.WARNING(f"  WARN: {warning}"))
            for error in report.errors:
                self.stdout.write(self.style.ERROR(f"  ERROR: {error}"))

        if not ok:
            raise CommandError(
                f"Organ asset validation failed ({len(report.errors)} error(s), "
                f"{len(report.warnings)} warning(s))."
            )
