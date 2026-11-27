# LoginView y LogoutView implementan los flujos de sesión de Django.
from django.contrib.auth.views import LoginView, LogoutView

# Importa el formulario visual que seguirá validando AuthenticationForm.
from .forms import MyAuthenticationForm


# UD5.2.b: Autentica mediante correo y redirige al panel principal.
class MyLoginView(LoginView):
    # Plantilla que contiene el formulario de acceso del proyecto.
    template_name = 'usuarios/login.html'
    # Sustituye la presentación estándar por nuestro formulario con Crispy.
    authentication_form = MyAuthenticationForm
    # Si ya hay sesión, evita mostrar otra vez el formulario de login.
    redirect_authenticated_user = True


# UD5.2.c: Cierra la sesión mediante una petición POST y vuelve al login.
class MyLogoutView(LogoutView):
    # Después de cerrar la sesión lleva al usuario a la pantalla de acceso.
    next_page = 'login'

