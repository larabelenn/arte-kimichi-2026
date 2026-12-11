from django.urls import path
from . import views

urlpatterns = [
    # Seguimiento publico
    path('', views.SeguimientoPublicoView.as_view(), name='seguimiento_publico'),
    path('consultar/', views.ConsultarPedidoView.as_view(), name='consultar_pedido'),

    # Administracion interna
    path('progresos/', views.ProgresoListView.as_view(), name='progresos'),
    path('crear/', views.ProgresoCreateView.as_view(), name='progreso_crear'),
    path('<int:pk>/editar/', views.ProgresoUpdateView.as_view(), name='progreso_editar'),
    path('<int:pk>/eliminar/', views.ProgresoDeleteView.as_view(), name='progreso_eliminar'),
]
