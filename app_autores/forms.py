from django import forms
from .models import Autor, Libro

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nombre', 'apellido', 'nacionalidad', 'fecha_nacimiento', 'bibliografia', 'pagina_web', 'foto_autor'] # ¡Añadir foto_autor!
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
        }

class LibroForm(forms.ModelForm):
    # ... (sin cambios)
    class Meta:
        model = Libro
        fields = ['titulo', 'autor', 'isbn', 'anio_publicacion', 'genero', 'precio_venta', 'stock']