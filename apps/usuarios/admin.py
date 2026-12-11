from django.contrib import admin
from .models import ClienteManual


@admin.register(ClienteManual)
class ClienteManualAdmin(admin.ModelAdmin):
    list_display = ('nombre_cliente', 'email', 'usuario')
    search_fields = ('nombre_cliente', 'email', 'usuario__username')
    list_filter = ('usuario',)
    ordering = ('nombre_cliente',)
