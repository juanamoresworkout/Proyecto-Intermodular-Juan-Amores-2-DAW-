# AuthenticationForm valida credenciales sin crear ni modificar el modelo.
# Los otros dos formularios gestionan usuarios y procesan sus contraseñas.
from django.contrib.auth.forms import (
    AuthenticationForm,
    UserChangeForm,
    UserCreationForm,
)

# FormHelper y los elementos de layout aplican el patrón visual de UD4.
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Column, Layout, Row

# Importa el modelo real al que se vinculan los formularios del administrador.
from .models import MyUser


# UD5.2.b: Presenta el correo y la contraseña con el estilo común del proyecto.
class MyAuthenticationForm(AuthenticationForm):

    # Personaliza la presentación después de que Django cree los campos.
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # El helper comunica a Crispy cómo debe representar el formulario.
        self.helper = FormHelper()
        # La etiqueta form ya existe en login.html y no debe duplicarse.
        self.helper.form_tag = False
        # Conserva el diseño por filas y columnas usado en billing y core.
        self.helper.layout = Layout(
            Row(
                Column('username', css_class='col-md-12'),
            ),
            Row(
                Column('password', css_class='col-md-12'),
            ),
        )


# UD5.1.a: Crea usuarios desde el administrador y cifra su contraseña con Django.
class MyUserCreationForm(UserCreationForm):

    # UserCreationForm crea password1/password2 y usa set_password al guardar.
    class Meta:
        # Sustituye el User predeterminado por nuestro modelo personalizado.
        model = MyUser
        # El administrador solicitará correo y nombre opcional, además del password.
        fields = ('email', 'username')


# UD5.1.a: Permite modificar un usuario sin mostrar ni guardar su contraseña real.
class MyUserChangeForm(UserChangeForm):

    # UserChangeForm muestra el hash como información, nunca la clave original.
    class Meta:
        model = MyUser
        # groups, user_permissions e is_superuser los hereda de PermissionsMixin.
        fields = (
            'email',
            'username',
            'is_active',
            'is_staff',
            'is_superuser',
            'groups',
            'user_permissions',
        )