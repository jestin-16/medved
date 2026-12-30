"""Custom Django test runner ensuring isolated temporary MEDIA_ROOT."""

import shutil
import tempfile

from django.conf import settings
from django.test.runner import DiscoverRunner


class IsolatedMediaTestRunner(DiscoverRunner):
    """Run tests against a temporary media directory so real uploads stay untouched."""

    def setup_test_environment(self, **kwargs):
        self._temp_media_dir = tempfile.mkdtemp(prefix="medved_test_media_")
        self._orig_media_root = settings.MEDIA_ROOT
        settings.MEDIA_ROOT = self._temp_media_dir
        super().setup_test_environment(**kwargs)

    def teardown_test_environment(self, **kwargs):
        super().teardown_test_environment(**kwargs)
        settings.MEDIA_ROOT = self._orig_media_root
        shutil.rmtree(self._temp_media_dir, ignore_errors=True)
