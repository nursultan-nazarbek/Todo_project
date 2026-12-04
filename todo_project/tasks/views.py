from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.core.paginator import Paginator


def task_list(request):
    tasks = Task.objects.all().order_by('-updated')

    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'tasks/task_list.html', {'page_obj': page_obj})


def task_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        priority = request.POST['priority']

        Task.objects.create(
            title=title,
            description=description,
            priority=priority
        )

        return redirect('/')

    return render(request, 'tasks/task_form.html')


def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.title = request.POST['title']
        task.description = request.POST['description']
        task.priority = request.POST['priority']
        task.save()

        return redirect('/')

    return render(request, 'tasks/task_form.html', {'task': task})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.delete()
        return redirect('/')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})