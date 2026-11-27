# AbstractBaseUser aporta la contraseña con hash y el control de sesión.
# BaseUserManager sirve de base para crear usuarios con campos personalizados.
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
# PermissionsMixin añade is_superuser, groups, user_permissions y sus métodos.
from django.contrib.auth.models import PermissionsMixin
# models contiene los tipos de campos que se guardan en la base de datos.
from django.db import models


# UD5.1.a: Gestiona la creación de usuarios identificados mediante su correo.
class MyUserManager(BaseUserManager):

    # Recibe el identificador principal y una contraseña todavía sin procesar.
    def create_user(self, email, password=None):
        # Un usuario no puede existir sin el correo que lo identifica.
        if not email:
            raise ValueError('Ha de proporcionar un e-mail válido')

        # self.model crea una instancia de MyUser sin guardarla todavía.
        user = self.model(
            # normalize_email normaliza especialmente el dominio del correo.
            email=self.normalize_email(email),
        )
        # El Anexo I activa los usuarios creados mediante este manager.
        user.is_active = True
        # set_password genera el hash; nunca guarda la contraseña en claro.
        user.set_password(password)
        # using=self._db respeta la base de datos utilizada por el manager.
        user.save(using=self._db)
        # Devuelve el usuario ya guardado para que pueda seguir utilizándose.
        return user

    # Django llama a este método desde el comando createsuperuser.
    def create_superuser(self, email, password):
        # El superusuario también necesita un correo identificador.
        if not email:
            raise ValueError('Ha de proporcionar un e-mail válido')

        # Crea la instancia con el correo normalizado antes de guardarla.
        user = self.model(
            email=self.normalize_email(email),
        )
        # Convierte la contraseña recibida en un hash seguro.
        user.set_password(password)
        # is_staff permite entrar al administrador de Django.
        user.is_staff = True
        # is_active permite que el backend acepte su autenticación.
        user.is_active = True
        # is_superuser procede de PermissionsMixin y concede todos los permisos.
        user.is_superuser = True
        # Guarda el superusuario en la base asociada al manager.
        user.save(using=self._db)
        # Devuelve la instancia creada por el comando.
        return user


# UD5.1.a: Sustituye el usuario predeterminado para usar el correo como identificador.
# AbstractBaseUser aporta autenticación y PermissionsMixin autorización.
class MyUser(AbstractBaseUser, PermissionsMixin):
    # El nombre de usuario se conserva, pero deja de ser obligatorio.
    username = models.CharField(
        verbose_name='nombre de usuario',
        max_length=150,
        null=True,
        blank=True,
    )
    # El correo es único porque será el identificador de autenticación.
    email = models.EmailField(
        verbose_name='correo electrónico',
        unique=True,
    )
    # auto_now_add completa esta fecha únicamente al crear el registro.
    create_date = models.DateTimeField(
        verbose_name='fecha de creación',
        auto_now_add=True,
    )
    # auto_now actualiza esta fecha cada vez que se guarda el usuario.
    update_date = models.DateTimeField(
        verbose_name='fecha de actualización',
        auto_now=True,
    )
    # Controla si el usuario puede entrar en el administrador.
    is_staff = models.BooleanField(
        verbose_name='es parte del equipo',
        default=False,
    )
    # Permite desactivar el acceso sin eliminar el usuario ni su historial.
    is_active = models.BooleanField(
        verbose_name='está activo',
        default=False,
    )

    # Sustituye el manager genérico por el adaptado al inicio mediante correo.
    objects = MyUserManager()

    # Indica al backend que debe identificar al usuario por su correo.
    USERNAME_FIELD = 'email'
    # createsuperuser no pedirá otros campos además de correo y contraseña.
    REQUIRED_FIELDS = []

    # Configura cómo se presenta y ordena el modelo dentro de Django.
    class Meta:
        verbose_name = 'usuario'
        verbose_name_plural = 'usuarios'
        ordering = ['email']

    # El administrador y las plantillas representarán al usuario por su correo.
    def __str__(self):
        return self.email
