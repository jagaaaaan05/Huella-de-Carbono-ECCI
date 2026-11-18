from django.apps import AppConfig
from django.db.models.signals import post_migrate


def create_role_groups(sender, **kwargs):
    """Crea los grupos de roles (administrador, operativo, auditor) si no existen."""
    from django.contrib.auth.models import Group

    from .permissions import ROLES

    for name in ROLES:
        Group.objects.get_or_create(name=name)


class CarbonFootprintConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'carbon_footprint'

    def ready(self):
        post_migrate.connect(create_role_groups, sender=self)
