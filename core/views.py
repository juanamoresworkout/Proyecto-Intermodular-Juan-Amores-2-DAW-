from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)
from django.urls import reverse_lazy

# UD5.3: Importa la protección reutilizable junto con los mixins de CRUD.
from common.mixins import (
    CreateUpdateContextMixin,
    CreateUpdateSuccessMixin,
    DeleteContextMixin,
    LoginRequiredViewMixin,
    OrderingMixin,
    ProtectedDeleteMixin,
)

from .forms import (
    CategoriaServicioForm,
    ExcepcionHorarioForm,
    HorarioSemanalForm,
    PeluqueroForm,
    ReservaForm,
    ServicioForm,
)
from .mixins import ReservaMixin
from .models import (
    CategoriaServicio,
    ExcepcionHorario,
    HorarioSemanal,
    Peluquero,
    Reserva,
    Servicio,
)

# UD4.2.a: Las vistas reutilizan sus ModelForm y colocan los mixins antes de
# la CBV; Reserva deja sus cálculos derivados fuera del formulario y cada
# borrado regresa al listado configurado en su success_url.
# UD5.3: LoginRequiredViewMixin aparece primero en las treinta vistas para que
# login_required compruebe la sesión antes de procesar datos de reservas.

# UD3.7.a: Muestra todas las categorías de servicios.
class CategoriaServicioListView(
    LoginRequiredViewMixin,
    OrderingMixin,
    ListView,
):
    model = CategoriaServicio
    template_name = 'core/categoria_servicio_list.html'
    paginate_by = 5


# UD3.7.a: Muestra una categoría de servicio mediante su PK.
class CategoriaServicioDetailView(LoginRequiredViewMixin, DetailView):
    model = CategoriaServicio
    template_name = 'core/categoria_servicio_detail.html'
    context_object_name = 'categoria_servicio'


# UD4.2.a: Permite crear categorías mediante el formulario generado por Django.
class CategoriaServicioCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = CategoriaServicio
    form_class = CategoriaServicioForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear categoría de servicio'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'categoria_servicio_update'
    success_message = "Categoría '{object}' creada correctamente."


# UD4.2.a: Permite modificar una categoría existente.
class CategoriaServicioUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = CategoriaServicio
    form_class = CategoriaServicioForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar categoría de servicio'
    url_borrado = 'categoria_servicio_delete'
    success_url_name = 'categoria_servicio_update'
    success_message = "Categoría '{object}' actualizada correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar una categoría.
class CategoriaServicioDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = CategoriaServicio
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar categoría de servicio'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar la categoría {object}?'
    )
    success_url = reverse_lazy('categoria_servicio_list')


# UD3.7.a: Muestra todos los servicios.
class ServicioListView(LoginRequiredViewMixin, OrderingMixin, ListView):
    model = Servicio
    template_name = 'core/servicio_list.html'
    paginate_by = 5


# UD3.7.a: Muestra un servicio mediante su PK.
class ServicioDetailView(LoginRequiredViewMixin, DetailView):
    model = Servicio
    template_name = 'core/servicio_detail.html'


# UD4.2.a: Permite crear servicios mediante el formulario generado por Django.
class ServicioCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = Servicio
    form_class = ServicioForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear servicio'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'servicio_update'
    success_message = "Servicio '{object}' creado correctamente."


# UD4.2.a: Permite modificar un servicio existente.
class ServicioUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = Servicio
    form_class = ServicioForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar servicio'
    url_borrado = 'servicio_delete'
    success_url_name = 'servicio_update'
    success_message = "Servicio '{object}' actualizado correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar un servicio.
class ServicioDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = Servicio
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar servicio'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar el servicio {object}?'
    )
    success_url = reverse_lazy('servicio_list')


# UD3.7.a: Muestra todos los peluqueros.
class PeluqueroListView(LoginRequiredViewMixin, OrderingMixin, ListView):
    model = Peluquero
    template_name = 'core/peluquero_list.html'
    paginate_by = 5


# UD3.7.a: Muestra un peluquero mediante su PK.
class PeluqueroDetailView(LoginRequiredViewMixin, DetailView):
    model = Peluquero
    template_name = 'core/peluquero_detail.html'


# UD4.2.a: Permite crear peluqueros mediante el formulario generado por Django.
class PeluqueroCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = Peluquero
    form_class = PeluqueroForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear peluquero'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'peluquero_update'
    success_message = "Peluquero '{object}' creado correctamente."


# UD4.2.a: Permite modificar los datos de un peluquero existente.
class PeluqueroUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = Peluquero
    form_class = PeluqueroForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar peluquero'
    url_borrado = 'peluquero_delete'
    success_url_name = 'peluquero_update'
    success_message = "Peluquero '{object}' actualizado correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar un peluquero.
class PeluqueroDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = Peluquero
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar peluquero'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar al peluquero {object}?'
    )
    success_url = reverse_lazy('peluquero_list')


# UD3.7.a: Muestra todos los horarios semanales.
class HorarioSemanalListView(
    LoginRequiredViewMixin,
    OrderingMixin,
    ListView,
):
    model = HorarioSemanal
    template_name = 'core/horario_semanal_list.html'
    paginate_by = 5


# UD3.7.a: Muestra un horario semanal mediante su PK.
class HorarioSemanalDetailView(LoginRequiredViewMixin, DetailView):
    model = HorarioSemanal
    template_name = 'core/horario_semanal_detail.html'
    context_object_name = 'horario_semanal'


# UD4.2.a: Permite crear horarios semanales mediante el formulario de Django.
class HorarioSemanalCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = HorarioSemanal
    form_class = HorarioSemanalForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear horario semanal'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'horario_semanal_update'
    success_message = "Horario '{object}' creado correctamente."


# UD4.2.a: Permite modificar un horario semanal existente.
class HorarioSemanalUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = HorarioSemanal
    form_class = HorarioSemanalForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar horario semanal'
    url_borrado = 'horario_semanal_delete'
    success_url_name = 'horario_semanal_update'
    success_message = "Horario '{object}' actualizado correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar un horario semanal.
class HorarioSemanalDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = HorarioSemanal
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar horario semanal'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar el horario {object}?'
    )
    success_url = reverse_lazy('horario_semanal_list')


# UD3.7.a: Muestra todas las excepciones de horario.
class ExcepcionHorarioListView(
    LoginRequiredViewMixin,
    OrderingMixin,
    ListView,
):
    model = ExcepcionHorario
    template_name = 'core/excepcion_horario_list.html'
    paginate_by = 5


# UD3.7.a: Muestra una excepción de horario mediante su PK.
class ExcepcionHorarioDetailView(LoginRequiredViewMixin, DetailView):
    model = ExcepcionHorario
    template_name = 'core/excepcion_horario_detail.html'
    context_object_name = 'excepcion_horario'


# UD4.2.a: Permite crear excepciones de horario con el formulario de Django.
class ExcepcionHorarioCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = ExcepcionHorario
    form_class = ExcepcionHorarioForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear excepción de horario'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'excepcion_horario_update'
    success_message = "Excepción '{object}' creada correctamente."


# UD4.2.a: Permite modificar una excepción de horario existente.
class ExcepcionHorarioUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = ExcepcionHorario
    form_class = ExcepcionHorarioForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar excepción de horario'
    url_borrado = 'excepcion_horario_delete'
    success_url_name = 'excepcion_horario_update'
    success_message = "Excepción '{object}' actualizada correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar una excepción de horario.
class ExcepcionHorarioDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = ExcepcionHorario
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar excepción de horario'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar la excepción {object}?'
    )
    success_url = reverse_lazy('excepcion_horario_list')


# UD3.7.a: Muestra todas las reservas.
class ReservaListView(LoginRequiredViewMixin, OrderingMixin, ListView):
    model = Reserva
    template_name = 'core/reserva_list.html'
    paginate_by = 5


# UD3.7.a: Muestra una reserva mediante su PK.
class ReservaDetailView(LoginRequiredViewMixin, DetailView):
    model = Reserva
    template_name = 'core/reserva_detail.html'


# UD4.2.a: Crea reservas solicitando únicamente los datos elegidos por el usuario.
class ReservaCreateView(
    LoginRequiredViewMixin,
    ReservaMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = Reserva
    form_class = ReservaForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear reserva'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'reserva_update'
    success_message = "Reserva '{object}' creada correctamente."


# UD4.2.a: Actualiza una reserva y vuelve a calcular sus valores derivados.
class ReservaUpdateView(
    LoginRequiredViewMixin,
    ReservaMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = Reserva
    form_class = ReservaForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar reserva'
    url_borrado = 'reserva_delete'
    success_url_name = 'reserva_update'
    success_message = "Reserva '{object}' actualizada correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar una reserva.
class ReservaDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = Reserva
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar reserva'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar la reserva {object}?'
    )
    success_url = reverse_lazy('reserva_list')
