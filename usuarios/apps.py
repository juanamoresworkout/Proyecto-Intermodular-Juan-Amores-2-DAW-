# AppConfig contiene la configuración con la que Django registra una app.
from django.apps import AppConfig


# UD5.1.a: Identifica la aplicación que contiene el usuario personalizado.
class UsuariosConfig(AppConfig):
    # Usa claves enteras grandes cuando un modelo no declara su propia PK.
    default_auto_field = 'django.db.models.BigAutoField'
    # Debe coincidir con el nombre real del paquete de Python.
    name = 'usuarios'

