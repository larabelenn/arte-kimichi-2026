
from django.db.models import Q
from django.db import transaction
from apps.seguimiento.models import HistorialEstadoPedido
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
    DetailView,
)

from .models import Pedido
from .forms import PedidoForm
from apps.catalogos.models import EstadoPedido
from apps.usuarios.views import PersonalRequiredMixin


class PedidoListView(PersonalRequiredMixin, ListView):
    model = Pedido
    template_name = 'pedidos/pedidos.html'
    context_object_name = 'pedidos'

    def get_queryset(self):
        queryset = Pedido.objects.filter(
            id_usuario=self.request.user
        ).select_related(
            'id_estado',
            'id_cliente_manual'
        ).order_by('-fecha_inicio', '-pk')

        busqueda = self.request.GET.get('q', '').strip()
        estado = self.request.GET.get('estado', '').strip()
        pago = self.request.GET.get('pago', '').strip()
        entregado = self.request.GET.get('entregado', '').strip()

        if busqueda:
            queryset = queryset.filter(
                Q(titulo__icontains=busqueda) |
                Q(codigo_unico__icontains=busqueda) |
                Q(descripcion__icontains=busqueda) |
                Q(id_cliente_manual__nombre_cliente__icontains=busqueda) |
                Q(id_cliente_manual__email__icontains=busqueda)
            )

        if estado.isdigit() and len(estado) <= 18:
            queryset = queryset.filter(id_estado_id=int(estado))

        if pago in dict(Pedido.ESTADOS_PAGO):
            queryset = queryset.filter(estado_pago=pago)

        if entregado == 'si':
            queryset = queryset.filter(entregado=True)
        elif entregado == 'no':
            queryset = queryset.filter(entregado=False)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['estados_pedido'] = EstadoPedido.objects.filter(usuario=self.request.user)
        context['estados_pago'] = Pedido.ESTADOS_PAGO
        context['cantidad_pedidos'] = context['pedidos'].count()

        return context


class PedidoDetailView(PersonalRequiredMixin, DetailView):
    model = Pedido
    template_name = 'pedidos/pedido_detalle.html'
    context_object_name = 'pedido'

    def get_queryset(self):
        return Pedido.objects.filter(
            id_usuario=self.request.user
        ).select_related(
            'id_estado',
            'id_cliente_manual'
        ).prefetch_related(
            'etiquetas',
            'progresos',
            'historial'
        )


class PedidoCreateView(PersonalRequiredMixin, CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'pedidos/pedido_form.html'
    success_url = reverse_lazy('pedidos')

    def form_valid(self, form):
        form.instance.id_usuario = self.request.user

        with transaction.atomic():
            respuesta = super().form_valid(form)

            HistorialEstadoPedido.objects.create(
                id_pedido=self.object,
                estado_anterior='Sin estado',
                estado_nuevo=self.object.id_estado.nombre_estado
            )

        return respuesta

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields['id_cliente_manual'].queryset = (
            form.fields['id_cliente_manual'].queryset.filter(
                usuario=self.request.user
            )
        )

        form.fields['id_estado'].queryset = (
            form.fields['id_estado'].queryset.filter(
                usuario=self.request.user
            )
        )

        form.fields['etiquetas'].queryset = (
            form.fields['etiquetas'].queryset.filter(
                usuario=self.request.user
            )
        )

        return form


class PedidoUpdateView(PersonalRequiredMixin, UpdateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'pedidos/pedido_form.html'
    success_url = reverse_lazy('pedidos')

    def get_queryset(self):
        return Pedido.objects.filter(
            id_usuario=self.request.user
        )

    def form_valid(self, form):
        with transaction.atomic():
            anterior = self.get_queryset().select_for_update().get(
                pk=self.object.pk
            )

            estado_anterior = anterior.id_estado.nombre_estado

            respuesta = super().form_valid(form)

            if anterior.id_estado_id != self.object.id_estado_id:
                HistorialEstadoPedido.objects.create(
                    id_pedido=self.object,
                    estado_anterior=estado_anterior,
                    estado_nuevo=self.object.id_estado.nombre_estado
                )

        return respuesta

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields['id_cliente_manual'].queryset = (
            form.fields['id_cliente_manual'].queryset.filter(
                usuario=self.request.user
            )
        )

        form.fields['id_estado'].queryset = (
            form.fields['id_estado'].queryset.filter(
                usuario=self.request.user
            )
        )

        form.fields['etiquetas'].queryset = (
            form.fields['etiquetas'].queryset.filter(
                usuario=self.request.user
            )
        )

        return form


class PedidoDeleteView(PersonalRequiredMixin, DeleteView):
    model = Pedido
    template_name = 'pedidos/pedido_confirm_delete.html'
    success_url = reverse_lazy('pedidos')

    def get_queryset(self):
        return Pedido.objects.filter(
            id_usuario=self.request.user
        )
