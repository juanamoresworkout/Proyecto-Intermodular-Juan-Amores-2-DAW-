# admin permite registrar modelos en el panel de administración.
from django.contrib import admin
# UserAdmin incluye el tratamiento especial de contraseñas y permisos.
from django.contrib.auth.admin import UserAdmin

# Importa los formularios seguros que usará UserAdmin en cada operación.
from .forms import MyUserChangeForm, MyUserCreationForm
# Importa el modelo que se mostrará en la sección Usuarios.
from .models import MyUser


# UD5.1.a: Adapta el administrador para gestionar usuarios mediante su correo.
# El decorador registra MyUser usando la configuración de esta clase.
@admin.register(MyUser)
class MyUserAdmin(UserAdmin):
    # Formulario utilizado cuando se modifica un usuario existente.
    form = MyUserChangeForm
    # Formulario utilizado al pulsar Añadir usuario.
    add_form = MyUserCreationForm
    # Modelo administrado por esta configuración.
    model = MyUser

    # Columnas mostradas en el listado de usuarios.
    list_display = ('email', 'username', 'is_active', 'is_staff')
    # Filtros laterales para localizar usuarios por estado, permisos o grupos.
    list_filter = ('is_active', 'is_staff', 'is_superuser', 'groups')
    # Campos en los que actúa el buscador del administrador.
    search_fields = ('email', 'username')
    # Orden predeterminado del listado.
    ordering = ('email',)
    # Facilita asignar las relaciones heredadas groups y user_permissions.
    filter_horizontal = ('groups', 'user_permissions')
    # Estas fechas se calculan automáticamente y no deben editarse a mano.
    readonly_fields = ('last_login', 'create_date', 'update_date')

    # Organiza los campos mostrados al modificar un usuario.
    fieldsets = (
        # Datos principales de identificación y contraseña procesada.
        (None, {'fields': ('email', 'username', 'password')}),
        (
            'Permisos',
            {
                # is_superuser, groups y user_permissions vienen de PermissionsMixin.
                'fields': (
                    'is_active',
                    'is_staff',
                    'is_superuser',
                    'groups',
                    'user_permissions',
                ),
            },
        ),
        # Agrupa las fechas generadas por Django y por nuestro modelo.
        (
            'Fechas',
            {'fields': ('last_login', 'create_date', 'update_date')},
        ),
    )

    # Configura una pantalla de alta distinta a la pantalla de modificación.
    add_fieldsets = (
        (
            None,
            {
                # wide aprovecha el ancho disponible del formulario del admin.
                'classes': ('wide',),
                # password1 y password2 comprueban que la clave se repite bien.
                'fields': (
                    'email',
                    'username',
                    'password1',
                    'password2',
                    'is_active',
                    'is_staff',
                ),
            },
        ),
    )

