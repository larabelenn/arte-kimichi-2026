from django import forms
from .models import Pedido


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido

        fields = [
            'id_cliente_manual',
            'id_estado',
            'titulo',
            'descripcion',
            'estado_pago',
            'fecha_estimada_entrega',
            'entregado',
            'etiquetas',
        ]

        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Cuadro personalizado',
                'minlength': 3
            }),

            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),

            'fecha_estimada_entrega': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'id_cliente_manual': forms.Select(attrs={
                'class': 'form-control'
            }),

            'id_estado': forms.Select(attrs={
                'class': 'form-control'
            }),

            'estado_pago': forms.Select(attrs={
                'class': 'form-control'
            }),

            'etiquetas': forms.CheckboxSelectMultiple(),
        }

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo'].strip()

        if len(titulo) < 3:
            raise forms.ValidationError(
                'El título debe tener al menos 3 caracteres.'
            )

        return titulo