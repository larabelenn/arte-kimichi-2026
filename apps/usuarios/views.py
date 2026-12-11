from django.db.models import Q
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import ClienteManual
from .forms import ClienteManualForm, RegistroClienteForm
from apps.pedidos.models import Pedido


class PersonalRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated


class AccesoLoginView(LoginView):
    template_name = 'usuarios/login.html'

    def get_default_redirect_url(self):
        return reverse_lazy('dashboard')


def registro_cliente(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistroClienteForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(
                request,
                user,
                backend='django.contrib.auth.backends.ModelBackend'
            )
            return redirect('dashboard')
    else:
        form = RegistroClienteForm()

    return render(request, 'usuarios/registro.html', {
        'form': form
    })


@login_required
def dashboard(request):

    pedidos = Pedido.objects.filter(
        id_usuario=request.user
    )

    clientes = ClienteManual.objects.filter(
        usuario=request.user
    )

    contexto = {
        'total_pedidos': pedidos.count(),
        'pedidos_pendientes': pedidos.filter(
            entregado=False
        ).count(),
        'pedidos_entregados': pedidos.filter(
            entregado=True
        ).count(),
        'total_clientes': clientes.count(),
        'pedidos_recientes': pedidos.select_related(
            'id_estado',
            'id_cliente_manual'
        ).order_by('-fecha_inicio', '-pk')[:5],
    }

    return render(
        request,
        'usuarios/dashboard.html',
        contexto
    )



class ClienteListView(PersonalRequiredMixin, ListView):
    model = ClienteManual
    template_name = 'usuarios/clientes.html'
    context_object_name = 'clientes'

    def get_queryset(self):
        queryset = ClienteManual.objects.filter(
            usuario=self.request.user
        ).order_by('nombre_cliente')

        busqueda = self.request.GET.get('q', '').strip()

        if busqueda:
            queryset = queryset.filter(
                Q(nombre_cliente__icontains=busqueda) |
                Q(email__icontains=busqueda) |
                Q(notas__icontains=busqueda)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['cantidad_clientes'] = context['clientes'].count()

        return context



class ClienteCreateView(PersonalRequiredMixin, CreateView):
    model = ClienteManual
    form_class = ClienteManualForm
    template_name = 'usuarios/cliente_form.html'
    success_url = reverse_lazy('clientes')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class ClienteUpdateView(PersonalRequiredMixin, UpdateView):
    model = ClienteManual
    form_class = ClienteManualForm
    template_name = 'usuarios/cliente_form.html'
    success_url = reverse_lazy('clientes')

    def get_queryset(self):
        return ClienteManual.objects.filter(
            usuario=self.request.user
        )


class ClienteDeleteView(PersonalRequiredMixin, DeleteView):
    model = ClienteManual
    template_name = 'usuarios/cliente_confirm_delete.html'
    success_url = reverse_lazy('clientes')

    def get_queryset(self):
        return ClienteManual.objects.filter(
            usuario=self.request.user
        )
