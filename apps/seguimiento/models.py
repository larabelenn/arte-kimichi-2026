from django.db import models


class SeguimientoPedido(models.Model):
    id_pedido = models.ForeignKey(
        'pedidos.Pedido',
        on_delete=models.CASCADE,
        related_name='seguimientos'
    )

    email = models.EmailField()

    def __str__(self):
        return f'Seguimiento de {self.id_pedido.codigo_unico}'


class HistorialEstadoPedido(models.Model):
    id_pedido = models.ForeignKey(
        'pedidos.Pedido',
        on_delete=models.CASCADE,
        related_name='historial'
    )

    estado_anterior = models.CharField(max_length=30)
    estado_nuevo = models.CharField(max_length=30)
    fecha_cambio = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_cambio']
        verbose_name = 'Historial de estado'
        verbose_name_plural = 'Historial de estados'

    def __str__(self):
        return f'{self.id_pedido} - {self.estado_nuevo}'


class ProgresoVisual(models.Model):
    id_pedido = models.ForeignKey(
        'pedidos.Pedido',
        on_delete=models.CASCADE,
        related_name='progresos'
    )

    imagen = models.ImageField(
        upload_to='progresos/',
        blank=True,
        null=True
    )

    descripcion = models.TextField()
    fecha = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-fecha']
        verbose_name = 'Progreso visual'
        verbose_name_plural = 'Progresos visuales'

    def __str__(self):
        return f'Progreso de {self.id_pedido}'


class ComentarioProgreso(models.Model):
    id_progreso = models.ForeignKey(
        ProgresoVisual,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )

    nombre_autor = models.CharField(max_length=100)
    texto = models.TextField()
    fecha = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['fecha']
        verbose_name = 'Comentario'
        verbose_name_plural = 'Comentarios'

    def __str__(self):
        return f'Comentario de {self.nombre_autor}'