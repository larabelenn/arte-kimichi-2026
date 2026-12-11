import secrets

from django.conf import settings
from django.db import models


class Pedido(models.Model):

    ESTADOS_PAGO = [
        ('sin_pago', 'Sin pago'),
        ('parcialmente_pagado', 'Parcialmente pagado'),
        ('pagado', 'Pagado'),
    ]

    id_usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='pedidos'
    )

    id_cliente_manual = models.ForeignKey(
        'usuarios.ClienteManual',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='pedidos'
    )

    id_estado = models.ForeignKey(
        'catalogos.EstadoPedido',
        on_delete=models.PROTECT,
        related_name='pedidos'
    )

    codigo_unico = models.CharField(
        max_length=10,
        unique=True,
        editable=False
    )

    titulo = models.CharField(max_length=30)
    descripcion = models.TextField(blank=True)

    estado_pago = models.CharField(
        max_length=30,
        choices=ESTADOS_PAGO,
        default='sin_pago'
    )

    fecha_inicio = models.DateField(auto_now_add=True)
    fecha_estimada_entrega = models.DateField(
        null=True,
        blank=True
    )

    entregado = models.BooleanField(default=False)

    etiquetas = models.ManyToManyField(
        'catalogos.Etiqueta',
        through='catalogos.PedidoEtiqueta',
        related_name='pedidos',
        blank=True
    )

    def save(self, *args, **kwargs):
        if not self.codigo_unico:
            codigo = secrets.token_hex(5).upper()
            while Pedido.objects.filter(codigo_unico=codigo).exists():
                codigo = secrets.token_hex(5).upper()
            self.codigo_unico = codigo

        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['-fecha_inicio']