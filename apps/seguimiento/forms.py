from django import forms
from .models import ProgresoVisual


class ProgresoVisualForm(forms.ModelForm):
    class Meta:
        model = ProgresoVisual
        fields = ['id_pedido', 'imagen', 'descripcion']

        widgets = {
            'id_pedido': forms.Select(attrs={
                'class': 'form-control'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Contá cómo avanza este pedido...'
            }),
        }

    def clean_descripcion(self):
        descripcion = self.cleaned_data['descripcion'].strip()
        if len(descripcion) < 5:
            raise forms.ValidationError(
                'La descripción debe tener al menos 5 caracteres.'
            )
        return descripcion