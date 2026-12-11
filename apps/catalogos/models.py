from django.conf import settings
from django.db import models


class EstadoPedido(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='estados_pedido',
        null=True,
        blank=True
    )

    nombre_estado = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre_estado

    class Meta:
        verbose_name = 'Estado del pedido'
        verbose_name_plural = 'Estados de pedidos'
        ordering = ['nombre_estado']
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'nombre_estado'],
                name='estado_unico_por_artista'
            )
        ]


class Etiqueta(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='etiquetas_catalogo',
        null=True,
        blank=True
    )

    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = 'Etiqueta'
        verbose_name_plural = 'Etiquetas'
        ordering = ['nombre']
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'nombre'],
                name='etiqueta_unica_por_artista'
            )
        ]


class PedidoEtiqueta(models.Model):
    id_pedido = models.ForeignKey(
        'pedidos.Pedido',
        on_delete=models.CASCADE,
        related_name='relaciones_etiquetas'
    )

    id_etiqueta = models.ForeignKey(
        Etiqueta,
        on_delete=models.CASCADE,
        related_name='relaciones_pedidos'
    )

    class Meta:
        verbose_name = 'Etiqueta de pedido'
        verbose_name_plural = 'Etiquetas de pedidos'
        constraints = [
            models.UniqueConstraint(
                fields=['id_pedido', 'id_etiqueta'],
                name='etiqueta_unica_por_pedido'
            )
        ]

    def __str__(self):
        return f'{self.id_pedido} - {self.id_etiqueta}'