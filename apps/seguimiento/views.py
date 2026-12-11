
import re

from django.db.models import Q
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.shortcuts import render, redirect

from .models import ProgresoVisual
from .forms import ProgresoVisualForm
from apps.pedidos.models import Pedido
from apps.usuarios.views import PersonalRequiredMixin


# ==========================================
# SEGUIMIENTO PUBLICO PARA CLIENTES
# ==========================================

class SeguimientoPublicoView(View):
    template_name = 'seguimiento/consulta.html'

    def get(self, request):
        return render(request, self.template_name)


class ConsultarPedidoView(View):
    template_name = 'seguimiento/resultado.html'

    def get(self, request):
        return redirect('seguimiento_publico')

    def post(self, request):
        codigo = request.POST.get('codigo', '').strip().upper()

        pedido = None

        if re.fullmatch(r'[A-F0-9]{10}', codigo):
            pedido = (
                Pedido.objects
                .filter(codigo_unico=codigo)
                .select_related('id_estado')
                .prefetch_related('historial', 'progresos')
                .first()
            )

        if pedido is None:
            return render(request, self.template_name, {
                'error': 'No encontramos un pedido con ese código. Revisá que esté bien escrito e intentá nuevamente.'
            })

        return render(request, self.template_name, {
            'pedido': pedido,
        })


# ==========================================
# ADMINISTRACION INTERNA DE AVANCES
# ==========================================

class ProgresoListView(PersonalRequiredMixin, ListView):
    model = ProgresoVisual
    template_name = 'seguimiento/progresos.html'
    context_object_name = 'progresos'

    def get_queryset(self):
        queryset = ProgresoVisual.objects.filter(
            id_pedido__id_usuario=self.request.user
        ).select_related('id_pedido').order_by('-fecha', '-pk')

        busqueda = self.request.GET.get('q', '').strip()
        pedido = self.request.GET.get('pedido', '').strip()

        if busqueda:
            queryset = queryset.filter(
                Q(descripcion__icontains=busqueda) |
                Q(id_pedido__titulo__icontains=busqueda) |
                Q(id_pedido__codigo_unico__icontains=busqueda)
            )

        if pedido.isdigit() and len(pedido) <= 18:
            queryset = queryset.filter(id_pedido_id=int(pedido))

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['pedidos_disponibles'] = Pedido.objects.filter(
            id_usuario=self.request.user
        ).order_by('titulo')

        context['cantidad_progresos'] = context['progresos'].count()

        return context


class ProgresoCreateView(PersonalRequiredMixin, CreateView):
    model = ProgresoVisual
    form_class = ProgresoVisualForm
    template_name = 'seguimiento/progreso_form.html'
    success_url = reverse_lazy('progresos')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields['id_pedido'].queryset = (
            form.fields['id_pedido'].queryset.filter(
                id_usuario=self.request.user
            )
        )

        return form


class ProgresoUpdateView(PersonalRequiredMixin, UpdateView):
    model = ProgresoVisual
    form_class = ProgresoVisualForm
    template_name = 'seguimiento/progreso_form.html'
    success_url = reverse_lazy('progresos')

    def get_queryset(self):
        return ProgresoVisual.objects.filter(
            id_pedido__id_usuario=self.request.user
        )

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        form.fields['id_pedido'].queryset = (
            form.fields['id_pedido'].queryset.filter(
                id_usuario=self.request.user
            )
        )

        return form


class ProgresoDeleteView(PersonalRequiredMixin, DeleteView):
    model = ProgresoVisual
    template_name = 'seguimiento/progreso_confirm_delete.html'
    success_url = reverse_lazy('progresos')

    def get_queryset(self):
        return ProgresoVisual.objects.filter(
            id_pedido__id_usuario=self.request.user
        )
