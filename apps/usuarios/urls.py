
from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    path('', TemplateView.as_view(
        template_name='usuarios/inicio.html'
    ), name='inicio'),

    path('login/', views.AccesoLoginView.as_view(), name='login'),
    path('registro/', views.registro_cliente, name='registro'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('clientes/', views.ClienteListView.as_view(), name='clientes'),
    path('clientes/crear/', views.ClienteCreateView.as_view(), name='cliente_crear'),
    path('clientes/<int:pk>/editar/', views.ClienteUpdateView.as_view(), name='cliente_editar'),
    path('clientes/<int:pk>/eliminar/', views.ClienteDeleteView.as_view(), name='cliente_eliminar'),
]
