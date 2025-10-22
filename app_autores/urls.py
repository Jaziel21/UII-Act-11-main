from django.urls import path
from . import views

app_name = 'app_autores'

urlpatterns = [
    path('', views.listar_autores, name='listar_autores'),
    path('autor/<int:autor_id>/', views.detalle_autor, name='detalle_autor'),
    path('autor/crear/', views.crear_autor, name='crear_autor'),
    path('autor/editar/<int:autor_id>/', views.editar_autor, name='editar_autor'),
    path('autor/borrar/<int:autor_id>/', views.borrar_autor, name='borrar_autor'),
    path('autor/<int:autor_id>/libro/crear/', views.crear_libro, name='crear_libro'),
    path('libro/editar/<int:libro_id>/', views.editar_libro, name='editar_libro'),
    path('libro/borrar/<int:libro_id>/', views.borrar_libro, name='borrar_libro'),
]