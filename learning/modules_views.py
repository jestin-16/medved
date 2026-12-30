"""Compatibility re-exports for legacy imports of learning.modules_views."""

from .views.assistant import assistant_save_question, assistant_view
from .views.dashboards import faculty_analytics
from .views.offline import (
    api_offline_sync,
    health_check,
    offline_view,
    pwa_manifest,
    service_worker,
)
from .views.resources import (
    atlas_resources_api,
    faculty_resource_delete,
    faculty_resource_edit,
    faculty_resource_lessons_api,
    faculty_resources,
    resource_download,
)
from .views.simulations import (
    faculty_simulation_archive,
    faculty_simulation_choice_delete,
    faculty_simulation_choice_edit,
    faculty_simulation_create,
    faculty_simulation_delete,
    faculty_simulation_edit,
    faculty_simulation_restore,
    faculty_simulation_step_delete,
    faculty_simulation_step_edit,
    simulation_attempt_detail,
    simulation_detail,
    simulation_play,
    simulations,
)

__all__ = [
    "api_offline_sync",
    "assistant_save_question",
    "assistant_view",
    "atlas_resources_api",
    "faculty_analytics",
    "faculty_resource_delete",
    "faculty_resource_edit",
    "faculty_resource_lessons_api",
    "faculty_resources",
    "faculty_simulation_archive",
    "faculty_simulation_choice_delete",
    "faculty_simulation_choice_edit",
    "faculty_simulation_create",
    "faculty_simulation_delete",
    "faculty_simulation_edit",
    "faculty_simulation_restore",
    "faculty_simulation_step_delete",
    "faculty_simulation_step_edit",
    "health_check",
    "offline_view",
    "pwa_manifest",
    "resource_download",
    "service_worker",
    "simulation_attempt_detail",
    "simulation_detail",
    "simulation_play",
    "simulations",
]
