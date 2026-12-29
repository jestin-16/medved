from django.apps import AppConfig
from django.db.models.signals import post_migrate


def _setup_faculty_group(sender, **kwargs):
    from .roles import ensure_faculty_group

    ensure_faculty_group()


class LearningConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "learning"

    def ready(self):
        post_migrate.connect(_setup_faculty_group, sender=self)
