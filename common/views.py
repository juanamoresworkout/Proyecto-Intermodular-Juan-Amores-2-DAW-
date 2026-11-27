from django.views.generic import TemplateView

# Reutiliza la protección común antes de ejecutar TemplateView.
from .mixins import LoginRequiredViewMixin


# UD3.7.a: Muestra el panel principal de la aplicación.
# UD5.3: LoginRequiredViewMixin impide abrir el panel sin iniciar sesión.
class PanelView(LoginRequiredViewMixin, TemplateView):
    template_name = 'common/panel.html'
