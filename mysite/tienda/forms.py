from django import forms
from .models import Cliente, Direccion, Factura

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'apellidos', 'correo', 'telefono', 'direccion', 'tipo_cliente']

class DireccionForm(forms.ModelForm):
    class Meta:
        model = Direccion
        fields = ['calle', 'ciudad', 'estado', 'codigo_postal', 'pais', 'referencia']

class FacturaForm(forms.ModelForm):
    class Meta:
        model = Factura
        fields = ['fecha', 'total', 'metodo_pago', 'cliente', 'empleado', 'nombre_producto']
