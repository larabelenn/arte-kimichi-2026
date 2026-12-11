from django.contrib import admin
from .models import (
    SeguimientoPedido,
    HistorialEstadoPedido,
    ProgresoVisual,
    ComentarioProgreso,
)


@admin.register(SeguimientoPedido)
class SeguimientoPedidoAdmin(admin.ModelAdmin):
    list_display = ('id_pedido', 'email')
    search_fields = (
        'email',
        'id_pedido__titulo',
        'id_pedido__codigo_unico',
    )
    ordering = ('email',)


@admin.register(HistorialEstadoPedido)
class HistorialEstadoPedidoAdmin(admin.ModelAdmin):
    list_display = (
        'id_pedido',
        'estado_anterior',
        'estado_nuevo',
        'fecha_cambio',
    )
    search_fields = (
        'id_pedido__titulo',
        'estado_anterior',
        'estado_nuevo',
    )
    list_filter = ('estado_nuevo', 'fecha_cambio')
    ordering = ('-fecha_cambio',)


@admin.register(ProgresoVisual)
class ProgresoVisualAdmin(admin.ModelAdmin):
    list_display = ('id_pedido', 'descripcion', 'fecha')
    search_fields = ('id_pedido__titulo', 'descripcion')
    list_filter = ('fecha',)
    ordering = ('-fecha',)


@admin.register(ComentarioProgreso)
class ComentarioProgresoAdmin(admin.ModelAdmin):
    list_display = ('nombre_autor', 'id_progreso', 'fecha')
    search_fields = ('nombre_autor', 'texto')
    list_filter = ('fecha',)
    ordering = ('-fecha',)
