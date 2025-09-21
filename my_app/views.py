from django.shortcuts import render, redirect
from .models import Task
from .forms import TodoForm
from django.views.generic import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import UpdateView, DeleteView
from django.urls import reverse_lazy
# Create your views here.

class TaskListView(ListView):
    model = Task
    template_name = 'my_app/index.html'
    context_object_name = 'task_list'

class TaskDetailView(DetailView):
    model = Task
    template_name = 'my_app/detail.html'
    context_object_name = 'task'

class TaskUpdateView(UpdateView):
    model = Task
    template_name = 'my_app/update.html'
    context_object_name = 'task'
    fields = ('name', 'priority', 'desc', 'date')

    def get_success_url(self):
        return reverse_lazy('cbvdetail', kwargs={'pk':self.object.id})
    
class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'my_app/delete.html'
    success_url = reverse_lazy('cbvindex')


def index(request):
    task_list = Task.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name','')
        priority = request.POST.get('priority','')
        desc = request.POST.get('desc', '')
        date = request.POST.get('date', '')
        task = Task(name = name, priority = priority, desc = desc, date = date)
        task.save()
        return redirect('/')
    context = {
        'task_list':task_list,
    }
    return render(request, 'my_app/index.html', context)

def delete(request, task_id):
    task = Task.objects.get(id=task_id)
    if request.method == 'POST':
        task.delete()
        return redirect('/')
    context = {
        'task':task,
    }
    return render(request,'my_app/delete.html', context)

def update(request, id):
    task = Task.objects.get(id=id)
    form = TodoForm(request.POST or None, instance=task)
    context = {
        'form':form,
        'task':task,
    }
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request, 'my_app/edit.html', context)
