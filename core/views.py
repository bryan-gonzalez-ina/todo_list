from django.shortcuts import render, redirect
from .models import Tarea





def lista_tareas(request):
    tareas = Tarea.objects.all()  # Trae todas las tareas

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')

        if titulo:  # Solo guarda si el título no está vacío
            Tarea.objects.create(titulo=titulo, descripcion=descripcion)

        return redirect('lista_tareas')  # Redirige para actualizar la lista

    return render(request, 'core/lista_tareas.html', {'tareas': tareas})
