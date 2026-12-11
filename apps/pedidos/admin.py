from django.contrib import admin
from .models import Pedido


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'codigo_unico',
        'id_usuario',
        'id_cliente_manual',
        'id_estado',
        'estado_pago',
        'fecha_inicio',
        'fecha_estimada_entrega',
        'entregado',
    )

    search_fields = (
        'titulo',
        'descripcion',
        'codigo_unico',
        'id_cliente_manual__nombre_cliente',
        'id_cliente_manual__email',
        'id_usuario__username',
    )

    list_filter = (
        'id_estado',
        'estado_pago',
        'entregado',
        'fecha_inicio',
    )

    ordering = ('-fecha_inicio',)
    readonly_fields = ('codigo_unico', 'fecha_inicio')
    list_per_page = 20
