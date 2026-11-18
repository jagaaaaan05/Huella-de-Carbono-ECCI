"""Asigna un rol (administrador, operativo o auditor) a un usuario existente.

Uso: python manage.py asignar_rol <usuario> <rol>
El usuario se crea antes con `createsuperuser` o desde /admin/. Un usuario queda con un solo rol.
"""

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand, CommandError

from carbon_footprint.permissions import ROLES


class Command(BaseCommand):
    help = 'Asigna un rol (administrador, operativo o auditor) a un usuario existente.'

    def add_arguments(self, parser):
        parser.add_argument('usuario')
        parser.add_argument('rol', choices=ROLES)

    def handle(self, *args, **options):
        User = get_user_model()
        try:
            user = User.objects.get(**{User.USERNAME_FIELD: options['usuario']})
        except User.DoesNotExist as exc:
            raise CommandError(f"El usuario '{options['usuario']}' no existe.") from exc

        user.groups.remove(*Group.objects.filter(name__in=ROLES))
        group, _ = Group.objects.get_or_create(name=options['rol'])
        user.groups.add(group)
        self.stdout.write(self.style.SUCCESS(f"{user.get_username()} ahora tiene el rol '{options['rol']}'."))
