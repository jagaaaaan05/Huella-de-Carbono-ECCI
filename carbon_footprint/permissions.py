"""Roles y permisos del sistema (anteproyecto: operativo, auditor, administrador).

Los roles son grupos de Django con esos nombres (se crean solos al ejecutar `migrate`).
Un superusuario cuenta como administrador. Un usuario sin ninguno de los tres grupos no
puede usar la API.

- administrador: lectura y escritura en todo, incluidos los catálogos (sedes, fuentes,
  factores de emisión y tipos).
- operativo: lectura de todo; escribe periodos y registros de actividad y ejecuta cálculos.
- auditor: solo lectura (registros, catálogos e histórico de cálculos).
"""

from rest_framework.permissions import SAFE_METHODS, BasePermission

ROLE_ADMIN = 'administrador'
ROLE_OPERATIVO = 'operativo'
ROLE_AUDITOR = 'auditor'
ROLES = (ROLE_ADMIN, ROLE_OPERATIVO, ROLE_AUDITOR)

# Roles que pueden crear, editar o borrar registros de actividad y ejecutar cálculos.
WRITE_ROLES = (ROLE_ADMIN, ROLE_OPERATIVO)


def get_role(user):
    """Devuelve el rol más alto del usuario o None si no tiene ninguno."""
    if not user or not user.is_authenticated or not user.is_active:
        return None
    if user.is_superuser:
        return ROLE_ADMIN
    names = set(user.groups.values_list('name', flat=True))
    for role in ROLES:
        if role in names:
            return role
    return None


class RolePermission(BasePermission):
    """Lectura para cualquier rol; escritura solo para administrador y operativo."""

    message = 'Tu rol no permite modificar datos.'

    def has_permission(self, request, view):
        role = get_role(request.user)
        if role is None:
            self.message = 'Necesitas iniciar sesión con un usuario que tenga un rol asignado.'
            return False
        if request.method in SAFE_METHODS:
            return True
        return role in WRITE_ROLES


class CatalogRolePermission(BasePermission):
    """Catálogos y parámetros: lectura para cualquier rol; escritura solo del administrador."""

    message = 'Solo el administrador puede modificar los catálogos.'

    def has_permission(self, request, view):
        role = get_role(request.user)
        if role is None:
            self.message = 'Necesitas iniciar sesión con un usuario que tenga un rol asignado.'
            return False
        if request.method in SAFE_METHODS:
            return True
        return role == ROLE_ADMIN
