"""Tests for MBBS-013 AssetAttribution model and admin permissions."""

import hashlib
from pathlib import Path

from django.contrib.admin.sites import site as admin_site
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import RequestFactory, TestCase
from django.utils import timezone

from .models import AssetAttribution


class AssetAttributionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        users = get_user_model().objects
        cls.admin = users.create_superuser("admin-m13", "a@example.org", "pw")
        cls.faculty = users.create_user("fac-m13", is_staff=True)
        cls.student = users.create_user("stu-m13")

    def test_defaults_unverified_and_not_publication_eligible(self):
        asset = AssetAttribution.objects.create(
            title="Synthetic Histology Slide",
            asset_type=AssetAttribution.TYPE_HISTOLOGY,
            source_name="Synthetic Dept",
            licence_code="CC BY 4.0",
        )
        asset.full_clean()
        self.assertFalse(asset.licence_verified)
        self.assertIsNone(asset.verified_by)
        self.assertIsNone(asset.verified_at)
        self.assertEqual(asset.academic_review_status, AssetAttribution.REVIEW_PENDING)
        self.assertFalse(asset.deidentification_confirmed)
        self.assertFalse(asset.is_publication_eligible)
        self.assertIn("unverified", str(asset))

    def test_verified_licence_requires_evidence_and_separate_academic_approval(self):
        now = timezone.now()
        asset = AssetAttribution.objects.create(
            title="Verified Model",
            asset_type=AssetAttribution.TYPE_MODEL_3D,
            source_name="Open Anatomy Project",
            source_url="https://example.org/model",
            doi="10.1000/synthetic-doi",
            licence_code="CC BY 4.0",
            attribution_text="Credit: Open Anatomy Project (CC BY 4.0).",
            licence_verified=True,
            verified_by=self.admin,
            verified_at=now,
            checksum_sha256="c" * 64,
        )
        asset.full_clean()
        # Verified licence alone does NOT grant publication eligibility without academic approval!
        self.assertTrue(asset.licence_verified)
        self.assertFalse(asset.is_publication_eligible)

        asset.academic_review_status = AssetAttribution.REVIEW_APPROVED
        asset.save(update_fields=["academic_review_status"])
        self.assertTrue(asset.is_publication_eligible)

        # If consent is required, deidentification must be confirmed before eligibility.
        asset.consent_required = True
        asset.save(update_fields=["consent_required"])
        self.assertFalse(asset.is_publication_eligible)
        asset.deidentification_confirmed = True
        asset.save(update_fields=["deidentification_confirmed"])
        self.assertTrue(asset.is_publication_eligible)

    def test_invalid_verification_combinations_rejected(self):
        now = timezone.now()
        # Missing verifier / timestamp / licence / attribution when verified=True.
        with self.assertRaises(ValidationError) as ctx:
            AssetAttribution.objects.create(
                title="Incomplete Verified",
                source_name="Org",
                licence_verified=True,
            )
        self.assertIn("verified_by", ctx.exception.message_dict)
        self.assertIn("verified_at", ctx.exception.message_dict)
        self.assertIn("licence_code", ctx.exception.message_dict)
        self.assertIn("attribution_text", ctx.exception.message_dict)

        # Setting verifier while licence_verified=False rejected.
        with self.assertRaises(ValidationError) as ctx:
            AssetAttribution.objects.create(
                title="Bad Unverified",
                source_name="Org",
                licence_verified=False,
                verified_by=self.admin,
                verified_at=now,
            )
        self.assertIn("licence_verified", ctx.exception.message_dict)

        # Database CheckConstraint also blocks inconsistent bulk/raw inserts.
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                AssetAttribution.objects.bulk_create(
                    [
                        AssetAttribution(
                            title="Bulk Bad",
                            source_name="Org",
                            licence_verified=True,
                            verified_by=None,
                            verified_at=None,
                        )
                    ]
                )

    def test_partial_update_prevents_stripping_verification_evidence(self):
        asset = AssetAttribution.objects.create(
            title="Valid Verified Asset",
            source_name="Org",
            licence_code="CC BY 4.0",
            attribution_text="Credit Org.",
            licence_verified=True,
            verified_by=self.admin,
            verified_at=timezone.now(),
        )
        asset.attribution_text = ""
        with self.assertRaises(ValidationError) as ctx:
            asset.save(update_fields=["attribution_text"])
        self.assertIn("attribution_text", ctx.exception.message_dict)
        asset.verified_by = None
        with self.assertRaises(ValidationError) as ctx:
            asset.save(update_fields=["verified_by_id"])
        self.assertIn("verified_by", ctx.exception.message_dict)
        # Clearing licence_verified AND verifier AND timestamp together succeeds.
        asset.refresh_from_db()
        asset.licence_verified = False
        asset.verified_by = None
        asset.verified_at = None
        asset.save(update_fields=["licence_verified", "verified_by", "verified_at"])
        asset.refresh_from_db()
        self.assertFalse(asset.licence_verified)
        self.assertIsNone(asset.verified_by_id)

    def test_checksum_validation_and_existing_asset_compatibility(self):
        asset = AssetAttribution.objects.create(
            title="Bad Checksum",
            source_name="Org",
            checksum_sha256="not-hex",
        )
        with self.assertRaises(ValidationError) as ctx:
            asset.full_clean()
        self.assertIn("checksum_sha256", ctx.exception.message_dict)

        # Compatibility check against existing read-only VH_F_Uterus.glb (never altered).
        glb = Path(__file__).parent / "static/learning/models/hra/VH_F_Uterus.glb"
        digest = hashlib.sha256(glb.read_bytes()).hexdigest()
        compat = AssetAttribution.objects.create(
            title="VH_F_Uterus (synthetic record test)",
            asset_type=AssetAttribution.TYPE_MODEL_3D,
            storage_path="learning/models/hra/VH_F_Uterus.glb",
            source_name="HuBMAP HRA (verify licence separately)",
            checksum_sha256=digest,
        )
        compat.full_clean()
        self.assertFalse(compat.licence_verified)
        self.assertFalse(compat.is_publication_eligible)

    def test_admin_permissions_restricted_to_superusers(self):
        self.assertIn(AssetAttribution, admin_site._registry)
        model_admin = admin_site._registry[AssetAttribution]
        self.assertIsNone(model_admin.actions)
        rf = RequestFactory()
        for user, expected in ((self.admin, True), (self.faculty, False), (self.student, False)):
            req = rf.get("/admin/learning/assetattribution/")
            req.user = user
            self.assertEqual(model_admin.has_module_permission(req), expected)
            self.assertEqual(model_admin.has_view_permission(req), expected)
            self.assertEqual(model_admin.has_add_permission(req), expected)
            self.assertEqual(model_admin.has_change_permission(req), expected)
            self.assertEqual(model_admin.has_delete_permission(req), expected)
