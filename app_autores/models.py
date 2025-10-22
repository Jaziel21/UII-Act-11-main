from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    bibliografia = models.TextField(blank=True, null=True)
    pagina_web = models.CharField(max_length=255, blank=True, null=True)
    foto_autor = models.ImageField(upload_to='autores/', blank=True, null=True) # ¡Añadir esta línea!

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ['apellido', 'nombre']

class Libro(models.Model):
    # ... (sin cambios por ahora)
    titulo = models.CharField(max_length=255)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    isbn = models.CharField(max_length=17, unique=True, blank=True, null=True)
    anio_publicacion = models.IntegerField(blank=True, null=True)
    genero = models.CharField(max_length=100, blank=True, null=True)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.titulo} ({self.autor.nombre} {self.autor.apellido})"

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros" # <-- ¡Correcto!
        ordering = ['titulo']