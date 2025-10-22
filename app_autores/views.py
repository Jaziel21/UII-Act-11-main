from django.shortcuts import render, get_object_or_404, redirect
from .models import Autor, Libro
from .forms import AutorForm, LibroForm

def listar_autores(request):
    # ... (sin cambios)
    autores = Autor.objects.all()
    return render(request, 'listar_autores.html', {'autores': autores})

def detalle_autor(request, autor_id):
    # ... (sin cambios)
    autor = get_object_or_404(Autor, id=autor_id)
    libros_del_autor = autor.libros.all()
    return render(request, 'detalle_autor.html', {'autor': autor, 'libros_del_autor': libros_del_autor})

def crear_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST, request.FILES) # ¡Añadir request.FILES!
        if form.is_valid():
            form.save()
            return redirect('app_autores:listar_autores')
    else:
        form = AutorForm()
    return render(request, 'formulario_autor.html', {'form': form, 'titulo': 'Crear Autor'})

def editar_autor(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    if request.method == 'POST':
        form = AutorForm(request.POST, request.FILES, instance=autor) # ¡Añadir request.FILES!
        if form.is_valid():
            form.save()
            return redirect('app_autores:detalle_autor', autor_id=autor.id)
    else:
        form = AutorForm(instance=autor)
    return render(request, 'formulario_autor.html', {'form': form, 'titulo': 'Editar Autor'})

# ... (El resto de vistas de libros sin cambios por ahora)
def borrar_autor(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    if request.method == 'POST':
        autor.delete()
        return redirect('app_autores:listar_autores')
    return render(request, 'confirmar_borrar_autor.html', {'autor': autor})

def crear_libro(request, autor_id):
    autor = get_object_or_404(Autor, id=autor_id)
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            libro = form.save(commit=False)
            libro.autor = autor # Asigna el autor al libro
            libro.save()
            return redirect('app_autores:detalle_autor', autor_id=autor.id)
    else:
        form = LibroForm(initial={'autor': autor}) # Pre-selecciona el autor
    return render(request, 'formulario_libro.html', {'form': form, 'titulo': f'Agregar Libro a {autor.nombre} {autor.apellido}', 'autor': autor})

def editar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect('app_autores:detalle_autor', autor_id=libro.autor.id)
    else:
        form = LibroForm(instance=libro)
    return render(request, 'formulario_libro.html', {'form': form, 'titulo': f'Editar Libro: {libro.titulo}', 'autor': libro.autor})

def borrar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    autor_id = libro.autor.id
    if request.method == 'POST':
        libro.delete()
        return redirect('app_autores:detalle_autor', autor_id=autor_id)
    return render(request, 'confirmar_borrar_libro.html', {'libro': libro, 'autor': libro.autor})