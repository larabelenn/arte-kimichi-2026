from django.conf import settings
from django.db import models


class ClienteManual(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='clientes'
    )
    nombre_cliente = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    notas = models.TextField(blank=True)

    def __str__(self):
        return self.nombre_cliente

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['nombre_cliente']