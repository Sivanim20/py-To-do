from django.shortcuts import render, redirect,get_object_or_404
from .models import Task

def home(request):
    tasks = Task.objects.all()

    if request.method == 'POST':
        title = request.POST['title']
        Task.objects.create(title=title)
        return redirect('home')

    return render(request, 'home.html', {'tasks': tasks})

def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect('home')

def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('home')
def edit_task(request, task_id):
    task = Task.objects.get(id=task_id)

    if request.method == 'POST':
        task.title = request.POST['title']
        task.save()
        return redirect('home')

    return render(request, 'edit.html', {'task': task})
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed  # toggle completed status
    task.save()
    return redirect('home')  # redirect back to home page