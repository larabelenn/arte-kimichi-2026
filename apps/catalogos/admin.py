from django.contrib import admin
from .models import EstadoPedido, Etiqueta, PedidoEtiqueta


@admin.register(EstadoPedido)
class EstadoPedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_estado')
    search_fields = ('nombre_estado',)
    ordering = ('nombre_estado',)


@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    search_fields = ('nombre',)
    ordering = ('nombre',)


@admin.register(PedidoEtiqueta)
class PedidoEtiquetaAdmin(admin.ModelAdmin):
    list_display = ('id_pedido', 'id_etiqueta')
    search_fields = ('id_pedido__titulo', 'id_etiqueta__nombre')
    list_filter = ('id_etiqueta',)
    ordering = ('id_pedido',)
