from django.urls import path
from . import views

urlpatterns = [
    path('', views.PedidoListView.as_view(), name='pedidos'),
    path('crear/', views.PedidoCreateView.as_view(), name='pedido_crear'),
    path('<int:pk>/', views.PedidoDetailView.as_view(), name='pedido_detalle'),
    path('<int:pk>/editar/', views.PedidoUpdateView.as_view(), name='pedido_editar'),
    path('<int:pk>/eliminar/', views.PedidoDeleteView.as_view(), name='pedido_eliminar'),
]