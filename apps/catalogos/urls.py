
from django.urls import path
from . import views

app_name = 'catalogos'

urlpatterns = [
    path('', views.catalogos, name='inicio'),

    path('estados/crear/',
         views.crear_estado, name='crear_estado'),

    path('estados/<int:pk>/editar/',
         views.editar_estado, name='editar_estado'),

    path('estados/<int:pk>/eliminar/',
         views.eliminar_estado, name='eliminar_estado'),

    path('etiquetas/crear/',
         views.crear_etiqueta, name='crear_etiqueta'),

    path('etiquetas/<int:pk>/editar/',
         views.editar_etiqueta, name='editar_etiqueta'),

    path('etiquetas/<int:pk>/eliminar/',
         views.eliminar_etiqueta, name='eliminar_etiqueta'),
]
