
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.views.decorators.http import require_POST

from .models import EstadoPedido, Etiqueta


def es_personal(user):
    return user.is_authenticated


@login_required
@user_passes_test(es_personal)
def catalogos(request):
    return render(
        request,
        'catalogos/catalogos.html',
        {
            'estados': EstadoPedido.objects.filter(usuario=request.user).order_by('pk'),
            'etiquetas': Etiqueta.objects.filter(usuario=request.user).order_by('nombre'),
        }
    )


def guardar_elemento(request, modelo, campo, limite, pk=None):
    nombre = request.POST.get(campo, '').strip()

    objeto = (
        get_object_or_404(modelo, pk=pk, usuario=request.user)
        if pk is not None
        else modelo(usuario=request.user)
    )

    if not nombre:
        messages.error(request, 'Ingresá un nombre.')

    elif len(nombre) > limite:
        messages.error(
            request,
            f'El nombre no puede superar los {limite} caracteres.'
        )

    else:
        existentes = modelo.objects.filter(
            usuario=request.user, **{f'{campo}__iexact': nombre}
        )

        if pk is not None:
            existentes = existentes.exclude(pk=pk)

        if existentes.exists():
            messages.error(request, 'Ese nombre ya existe.')

        else:
            setattr(objeto, campo, nombre)

            try:
                with transaction.atomic():
                    objeto.save()

                messages.success(
                    request,
                    '¡Cambios guardados correctamente!'
                )

            except IntegrityError:
                messages.error(
                    request,
                    'No se pudo guardar. Revisá que el nombre no esté repetido.'
                )

    return redirect('catalogos:inicio')


@login_required
@user_passes_test(es_personal)
@require_POST
def crear_estado(request):
    return guardar_elemento(
        request, EstadoPedido, 'nombre_estado', 20
    )


@login_required
@user_passes_test(es_personal)
@require_POST
def editar_estado(request, pk):
    return guardar_elemento(
        request, EstadoPedido, 'nombre_estado', 20, pk
    )


@login_required
@user_passes_test(es_personal)
@require_POST
def eliminar_estado(request, pk):
    estado = get_object_or_404(EstadoPedido, pk=pk, usuario=request.user)

    try:
        estado.delete()
        messages.success(request, 'Estado eliminado.')

    except ProtectedError:
        messages.error(
            request,
            'No podés eliminar este estado porque está asociado a pedidos.'
        )

    return redirect('catalogos:inicio')


@login_required
@user_passes_test(es_personal)
@require_POST
def crear_etiqueta(request):
    return guardar_elemento(
        request, Etiqueta, 'nombre', 50
    )


@login_required
@user_passes_test(es_personal)
@require_POST
def editar_etiqueta(request, pk):
    return guardar_elemento(
        request, Etiqueta, 'nombre', 50, pk
    )


@login_required
@user_passes_test(es_personal)
@require_POST
def eliminar_etiqueta(request, pk):
    etiqueta = get_object_or_404(Etiqueta, pk=pk, usuario=request.user)

    if etiqueta.relaciones_pedidos.exists():
        messages.error(
            request,
            'No podés eliminar esta etiqueta porque está asociada a pedidos.'
        )

    else:
        etiqueta.delete()
        messages.success(request, 'Etiqueta eliminada.')

    return redirect('catalogos:inicio')
