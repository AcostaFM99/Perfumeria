from django import forms
from .models import Producto
from .models import Usuario

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'marca', 'modelo', 'precio', 'cantidad', 'imagen']


class RegistroUsuarioForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Contraseña'})
    )  # Campo tipo password

    class Meta:
        model = Usuario
        fields = ['name', 'email', 'password', 'telefono', 'direccion']
        labels = {
            'name': 'Nombre completo',
            'email': 'Correo electrónico',
            'password': 'Contraseña',
            'telefono': 'Teléfono',
            'direccion': 'Dirección de envío',
        }
        widgets = {
            'direccion': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Calle, número, ciudad, código postal'}),
            'name': forms.TextInput(attrs={'placeholder': 'Nombre completo'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ejemplo@correo.com'}),
            'telefono': forms.TextInput(attrs={'placeholder': '1234-5678'}),
        }