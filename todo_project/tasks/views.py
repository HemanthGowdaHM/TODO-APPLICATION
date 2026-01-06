from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Case, When, IntegerField

from .models import Task
from .forms import TaskForm


# -------------------------------
# Task List + Search + Pagination
# -------------------------------
def task_list(request):
    query = request.GET.get('search', '')

    tasks_qs = Task.objects.all()

    if query:
        tasks_qs = tasks_qs.filter(title__icontains=query)

    tasks = tasks_qs.order_by('due_date')

    # Build a priority queue for pending tasks: 
    # Sort by: 1) due_date (full datetime), 2) priority (High->Medium->Low)
    priority_queue = (
        tasks_qs
        .filter(completed=False)
        .annotate(
            priority_order=Case(
                When(priority='High', then=1),
                When(priority='Medium', then=2),
                When(priority='Low', then=3),
                default=4,
                output_field=IntegerField(),
            )
        )
        .order_by('due_date', 'priority_order')
    )

    # Pagination (5 tasks per page)
    paginator = Paginator(tasks, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'tasks': page_obj,
        'query': query
        , 'priority_queue': priority_queue,
    }
    return render(request, 'task_list.html', context)


# -------------------------------
# Add Task
# -------------------------------
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Task added successfully ✅")
            return redirect('task_list')
        else:
            messages.error(request, "Please correct the errors below ❌")
    else:
        form = TaskForm()

    return render(request, 'add_task.html', {'form': form})


# -------------------------------
# Update Task
# -------------------------------
def update_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully ✏️")
            return redirect('task_list')
        else:
            messages.error(request, "Please fix the errors below ❌")
    else:
        form = TaskForm(instance=task)

    return render(request, 'update_task.html', {'form': form})


# -------------------------------
# Delete Task
# -------------------------------
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.delete()
        return redirect(reverse('task_list'))

    return render(request, 'confirm_delete.html', {'task': task})
