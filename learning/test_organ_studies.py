"""Tests for MBBS-040 organ study registry, attribution gating, and offline GLB validator."""

from __future__ import annotations

import hashlib
import json
import struct
import tempfile
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from learning.models import AssetAttribution, FacultyApplication
from learning.organ_validator import validate_organ_asset
from learning.organs import (
    ORGAN_STUDIES,
    UTERUS_STUDY,
    OrganStructure,
    OrganStudyConfig,
    get_eligible_organ_studies,
    get_organ_study,
)
from learning.roles import ensure_faculty_group
from tests.preview.organ_preview import build_synthetic_organ_glb


class OrganValidatorTests(TestCase):
    def test_validates_bundled_uterus_v11_offline(self):
        out = StringIO()
        call_command("validate_organ_asset", "--organ-slug", "uterus", "--json", stdout=out)
        data = json.loads(out.getvalue())
        self.assertTrue(data["ok"])
        self.assertEqual(data["mesh_count"], 10)
        self.assertEqual(data["node_count"], 11)
        self.assertEqual(
            data["local_sha256"],
            "a484956788ecc2ab05ca7720d9b33d265677e238f144cc28481aad2f7a0c9a95",
        )
        self.assertEqual(data["expected_sha256_match"], True)
        self.assertEqual(data["unmapped_mesh_nodes"], ["VH_F_cornua"])
        self.assertEqual(data["group_node_crosswalk_matches"], ["VH_F_uterus"])
        self.assertEqual(data["orphan_crosswalk_nodes"], [])
        self.assertEqual(data["mismatched_ontology_ids"], {})
        self.assertEqual(data["external_uris"], [])

        # Strict mode fails because VH_F_cornua is unmapped in the upstream crosswalk.
        with self.assertRaises(CommandError):
            call_command(
                "validate_organ_asset", "--organ-slug", "uterus", "--strict", stdout=StringIO()
            )

    def test_validates_synthetic_fixture_and_manifest_match_and_mismatch(self):
        glb_bytes, cw_bytes = build_synthetic_organ_glb(include_unmapped_collar=False)
        sha = hashlib.sha256(glb_bytes).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            glb = t / "synth.glb"
            cw = t / "crosswalk.csv"
            manifest = t / "raw.manifest.csv"
            glb.write_bytes(glb_bytes)
            cw.write_bytes(cw_bytes)
            manifest.write_text(
                f"path,size,sha256,location\nsynth.glb,{len(glb_bytes)},{sha},git\n",
                encoding="utf-8",
            )
            rep = validate_organ_asset(
                glb,
                crosswalk_path=cw,
                manifest_path=manifest,
                required_nodes={"SYNTH_Base_Block": "SYNTH:0001"},
            )
            self.assertTrue(rep.ok(strict=True))
            self.assertEqual(rep.upstream_manifest_status, "matched")
            self.assertEqual(rep.mesh_count, 3)

            # Corrupt manifest hash -> mismatch error
            manifest.write_text(
                f"path,size,sha256,location\nsynth.glb,{len(glb_bytes)},{'0' * 64},git\n",
                encoding="utf-8",
            )
            bad_rep = validate_organ_asset(glb, crosswalk_path=cw, manifest_path=manifest)
            self.assertFalse(bad_rep.ok())
            self.assertEqual(bad_rep.upstream_manifest_status, "mismatch")

    def test_detects_crosswalk_duplicates_orphans_and_ontology_mismatches(self):
        glb_bytes, _ = build_synthetic_organ_glb(
            override_ids={"SYNTH_Base_Block": "SYNTH:WRONG"}
        )
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            glb = t / "synth.glb"
            cw = t / "crosswalk.csv"
            glb.write_bytes(glb_bytes)
            cw.write_text(
                "node_name,OntologyID,label\n"
                "SYNTH_Base_Block,SYNTH:0001,Base\n"
                "SYNTH_Base_Block,SYNTH:0001,Duplicate\n"
                "SYNTH_Ghost_Node,SYNTH:9999,Ghost\n",
                encoding="utf-8",
            )
            rep = validate_organ_asset(glb, crosswalk_path=cw)
            self.assertFalse(rep.ok())
            self.assertEqual(rep.duplicate_crosswalk_names, ["SYNTH_Base_Block"])
            self.assertEqual(rep.orphan_crosswalk_nodes, ["SYNTH_Ghost_Node"])
            self.assertIn("SYNTH_Base_Block", rep.mismatched_ontology_ids)
            self.assertIn("SYNTH_Aux_Collar", rep.unmapped_mesh_nodes)

    def test_rejects_corrupt_glb_and_external_uri(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            bad = t / "bad.glb"
            bad.write_bytes(b"NOTAGLB" + b"\x00" * 30)
            rep = validate_organ_asset(bad)
            self.assertFalse(rep.ok())
            self.assertTrue(any("magic" in e.lower() for e in rep.errors))

            # Minimal GLB JSON referencing an external buffer URI
            gltf = {
                "asset": {"version": "2.0"},
                "buffers": [{"byteLength": 16, "uri": "external.bin"}],
                "meshes": [{"primitives": []}],
                "nodes": [{"name": "N", "mesh": 0}],
            }
            jb = json.dumps(gltf).encode("utf-8")
            while len(jb) % 4:
                jb += b" "
            total = 12 + 8 + len(jb)
            ext_glb = t / "ext.glb"
            ext_glb.write_bytes(
                struct.pack("<III", 0x46546C67, 2, total)
                + struct.pack("<II", len(jb), 0x4E4F534A)
                + jb
            )
            ext_rep = validate_organ_asset(ext_glb)
            self.assertFalse(ext_rep.ok())
            self.assertEqual(ext_rep.external_uris, ["buffer[0]:external.bin"])


class OrganStudyRegistryAndAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.student = users.create_user("organ-student")
        cls.pending_faculty = users.create_user("organ-pending")
        FacultyApplication.objects.create(
            applicant=cls.pending_faculty,
            institution="Test College",
            department="Anatomy",
            status=FacultyApplication.STATUS_PENDING,
        )
        cls.faculty = users.create_user("organ-faculty", is_staff=True)
        cls.faculty.groups.add(ensure_faculty_group())
        cls.admin = users.create_superuser("organ-admin", "oa@example.org", "pw")

        cls.synthetic_study = OrganStudyConfig(
            slug="synthetic-test-organ",
            title="Synthetic Test Organ",
            page_title="Synthetic Test Organ",
            kicker="Test fixture",
            lead="Synthetic test organ gated by AssetAttribution.",
            back_label="← Back",
            back_url_name="kerala_map",
            model_static_path="learning/models/synthetic-test.glb",
            structures=(
                OrganStructure("Part A", "SYNTH_Base_Block", "SYNTH:0001"),
            ),
            rotation_deg=(0.0, 0.0, 90.0),
            requires_attribution_gate=True,
            faculty_notes={
                "Part A": ("Faculty only synthetic note.", "Try it.", "Q?", "A.")
            },
        )

    def test_uterus_preserves_route_config_no_switcher_and_role_notes(self):
        # Zero AssetAttribution rows required for legacy uterus study.
        self.assertEqual(AssetAttribution.objects.count(), 0)
        self.assertEqual(reverse("organ_study"), "/library/kerala/anatomy/uterus/")
        self.assertEqual(
            reverse("organ_study_detail", args=["uterus"]),
            "/library/kerala/anatomy/uterus/",
        )

        # Guest, student, pending faculty do NOT see draft notes or organ switcher.
        for user in (None, self.student, self.pending_faculty):
            self.client.logout()
            if user:
                self.client.force_login(user)
            res = self.client.get(reverse("organ_study"))
            self.assertEqual(res.status_code, 200)
            self.assertNotContains(res, "endometrium")
            self.assertNotContains(res, "organ-switcher")
            self.assertContains(res, "VH_F_lower_uterine_segment")
            self.assertContains(res, "[-60.0, 0.0, 0.0]")
            self.assertContains(res, "CC BY 4.0")

        # Approved faculty and admin DO see draft notes.
        for user in (self.faculty, self.admin):
            self.client.force_login(user)
            res = self.client.get(reverse("organ_study"))
            self.assertEqual(res.status_code, 200)
            self.assertContains(res, "endometrium")
            self.assertContains(res, "data-note=", count=3)

    def test_unknown_slug_returns_404(self):
        res = self.client.get(reverse("organ_study_detail", args=["nonexistent-organ"]))
        self.assertEqual(res.status_code, 404)

    def test_new_gated_study_follows_asset_attribution_eligibility_and_revocation(self):
        test_registry = {
            UTERUS_STUDY.slug: UTERUS_STUDY,
            self.synthetic_study.slug: self.synthetic_study,
        }
        with patch.dict(ORGAN_STUDIES, test_registry, clear=True):
            # 1. No AssetAttribution row -> ineligible (404, hidden from switcher).
            self.assertIsNone(get_organ_study(self.synthetic_study.slug))
            self.assertEqual(
                [s.slug for s in get_eligible_organ_studies()], ["uterus"]
            )
            self.assertEqual(
                self.client.get(
                    reverse("organ_study_detail", args=[self.synthetic_study.slug])
                ).status_code,
                404,
            )

            # 2. Verified licence alone without academic approval -> still ineligible.
            asset = AssetAttribution.objects.create(
                title="Synthetic Organ Fixture",
                asset_type=AssetAttribution.TYPE_MODEL_3D,
                storage_path=self.synthetic_study.model_static_path,
                source_name="Synthetic Unit Test Source",
                licence_code="CC BY 4.0",
                attribution_text="Synthetic test fixture attribution.",
                licence_verified=True,
                verified_by=self.admin,
                verified_at=timezone.now(),
                academic_review_status=AssetAttribution.REVIEW_PENDING,
            )
            self.assertIsNone(get_organ_study(self.synthetic_study.slug))

            # 3. Approved -> becomes eligible, direct route returns 200, switcher shown.
            asset.academic_review_status = AssetAttribution.REVIEW_APPROVED
            asset.save(update_fields=["academic_review_status"])
            self.assertEqual(
                [s.slug for s in get_eligible_organ_studies()],
                ["uterus", self.synthetic_study.slug],
            )
            res = self.client.get(
                reverse("organ_study_detail", args=[self.synthetic_study.slug])
            )
            self.assertEqual(res.status_code, 200)
            self.assertContains(res, "organ-switcher")
            self.assertContains(res, "Synthetic Test Organ")
            self.assertNotContains(res, "Faculty only synthetic note.")
            self.client.force_login(self.faculty)
            res_fac = self.client.get(
                reverse("organ_study_detail", args=[self.synthetic_study.slug])
            )
            self.assertContains(res_fac, "Faculty only synthetic note.")

            # 4. Consent required without deidentification -> immediately hidden again.
            asset.consent_required = True
            asset.save(update_fields=["consent_required"])
            self.assertEqual(
                self.client.get(
                    reverse("organ_study_detail", args=[self.synthetic_study.slug])
                ).status_code,
                404,
            )
            self.assertNotContains(self.client.get(reverse("organ_study")), "organ-switcher")

            # 5. Deidentified -> eligible again; revoking licence -> hidden again.
            asset.deidentification_confirmed = True
            asset.save(update_fields=["deidentification_confirmed"])
            self.assertEqual(
                self.client.get(
                    reverse("organ_study_detail", args=[self.synthetic_study.slug])
                ).status_code,
                200,
            )
            asset.licence_verified = False
            asset.verified_by = None
            asset.verified_at = None
            asset.save(update_fields=["licence_verified", "verified_by", "verified_at"])
            self.assertEqual(
                self.client.get(
                    reverse("organ_study_detail", args=[self.synthetic_study.slug])
                ).status_code,
                404,
            )
