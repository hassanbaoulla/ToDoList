from django.shortcuts import render,redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

# Create your views here.
def home(request):
    tasks = Task.objects.all().order_by('-created')
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('home')
    context={'tasks': tasks, 'form': TaskForm()}
    return render(request, 'pages/home.html', context)

def updateTask(request, id):
    task_item = Task.objects.get(id=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task_item)
        if form.is_valid():
            form.save()
            return redirect('home')
    context = {'form': TaskForm(instance=task_item)}
    return render(request, 'pages/update.html', context)

def deleteTask(request, id):
    task_item = Task.objects.get(id=id)
    if request.method == 'POST':
        
        task_item.delete()
        return redirect('home')
    context = {task_item: Task.objects.get(id=id)}
    return render(request, 'pages/delete.html', context)