# path conecta una dirección con su vista y le asigna un nombre reutilizable.
from django.urls import path

# Importa las dos vistas de sesión definidas dentro de la app.
from .views import MyLoginView, MyLogoutView


urlpatterns = [
    # UD5.2.b: Muestra y procesa el formulario de autenticación.
    # as_view convierte la clase en una función que el enrutador puede ejecutar.
    path('login/', MyLoginView.as_view(), name='login'),
    # UD5.2.c: Elimina la sesión autenticada del usuario.
    path('logout/', MyLogoutView.as_view(), name='logout'),
]
