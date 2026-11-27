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

# UD4.3.a: Los ModelForm centralizan los campos de creación y actualización.
from .forms import ClienteForm, CobroForm, FacturaForm
from .mixins import CobroMixin
from .models import Cliente, Factura, Cobro

# UD4.2.a: Las vistas reutilizan los ModelForm y los mixins antes de la CBV
# para aplicar primero el contexto, la validación o la protección compartida.
# UD5.3: LoginRequiredViewMixin aparece primero en las quince vistas para que
# login_required compruebe la sesión antes de leer o modificar facturación.

# UD3.7.a: Muestra el listado de clientes.
class ClienteListView(LoginRequiredViewMixin, OrderingMixin, ListView):
    model = Cliente
    template_name = 'billing/cliente_list.html'
    paginate_by = 5


# UD3.7.a: Muestra los datos de un cliente concreto.
class ClienteDetailView(LoginRequiredViewMixin, DetailView):
    model = Cliente
    template_name = 'billing/cliente_detail.html'

# UD4.2.a: Permite crear clientes mediante el formulario generado por Django.
class ClienteCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = Cliente
    # La vista delega la generación y validación en el ModelForm.
    form_class = ClienteForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear cliente'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'cliente_update'
    success_message = "Cliente '{object}' creado correctamente."


# UD4.2.a: Permite modificar los datos de un cliente existente.
class ClienteUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = Cliente
    # Reutiliza el mismo formulario para mantener idénticas reglas y campos.
    form_class = ClienteForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar cliente'
    url_borrado = 'cliente_delete'
    success_url_name = 'cliente_update'
    success_message = "Cliente '{object}' actualizado correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar un cliente.
class ClienteDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = Cliente
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar cliente'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar el cliente {object}?'
    )
    success_url = reverse_lazy('cliente_list')

# UD3.7.a: Muestra el listado completo de facturas.
class FacturaListView(LoginRequiredViewMixin, OrderingMixin, ListView):
    model = Factura
    template_name = 'billing/factura_list.html'
    paginate_by = 5

# UD3.7.a: Muestra los datos de una factura concreta.
class FacturaDetailView(LoginRequiredViewMixin, DetailView):
    model = Factura
    template_name = 'billing/factura_detail.html'


# UD4.2.a: Permite crear facturas mediante el formulario generado por Django.
class FacturaCreateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = Factura
    # FacturaForm impide guardar totales iguales o inferiores a cero.
    form_class = FacturaForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear factura'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'factura_update'
    success_message = "Factura '{object}' creada correctamente."


# UD4.2.a: Permite modificar los datos de una factura existente.
class FacturaUpdateView(
    LoginRequiredViewMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = Factura
    # Reutiliza los mismos campos y la misma validación que la creación.
    form_class = FacturaForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar factura'
    url_borrado = 'factura_delete'
    success_url_name = 'factura_update'
    success_message = "Factura '{object}' actualizada correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar una factura.
class FacturaDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = Factura
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar factura'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar la factura {object}?'
    )
    success_url = reverse_lazy('factura_list')


# UD3.7.a: Muestra el listado completo de cobros.
class CobroListView(LoginRequiredViewMixin, OrderingMixin, ListView):
    model = Cobro
    template_name = 'billing/cobro_list.html'
    paginate_by = 5


# UD3.7.a: Muestra los datos de un cobro concreto.
class CobroDetailView(LoginRequiredViewMixin, DetailView):
    model = Cobro
    template_name = 'billing/cobro_detail.html'


# UD4.2.a: Permite crear cobros mediante el formulario generado por Django.
class CobroCreateView(
    LoginRequiredViewMixin,
    CobroMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    CreateView,
):
    model = Cobro
    # El formulario valida el importe y el mixin comprueba el acumulado.
    form_class = CobroForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = 'Crear cobro'
    titulo_actualizacion = None
    url_borrado = None
    success_url_name = 'cobro_update'
    success_message = "Cobro '{object}' creado correctamente."


# UD4.2.a: Permite modificar los datos de un cobro existente.
class CobroUpdateView(
    LoginRequiredViewMixin,
    CobroMixin,
    CreateUpdateSuccessMixin,
    CreateUpdateContextMixin,
    UpdateView,
):
    model = Cobro
    # Reutiliza las mismas dos capas de validación que la creación.
    form_class = CobroForm
    template_name = 'common/base_create_update.html'
    titulo_creacion = None
    titulo_actualizacion = 'Actualizar cobro'
    url_borrado = 'cobro_delete'
    success_url_name = 'cobro_update'
    success_message = "Cobro '{object}' actualizado correctamente."


# UD4.2.a: Solicita confirmación antes de eliminar un cobro.
class CobroDeleteView(
    LoginRequiredViewMixin,
    ProtectedDeleteMixin,
    DeleteContextMixin,
    DeleteView,
):
    model = Cobro
    template_name = 'common/base_confirm_delete.html'
    titulo = 'Eliminar cobro'
    mensaje_confirmacion = (
        '¿Está seguro de que desea eliminar el cobro {object}?'
    )
    success_url = reverse_lazy('cobro_list')
