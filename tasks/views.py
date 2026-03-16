from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.contrib.auth.decorators import login_required
from .forms import TaskForm, CustomAuthenticationForm
from django.contrib.auth.views import LoginView
from django.core.paginator import Paginator
from django.contrib import messages

class CustomLoginView(LoginView):
    template_name = "tasks/login.html"
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True


def home(request):
    return render(request, "home.html")


@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user).order_by("-id")

    priority = request.GET.get("priority", "")
    status = request.GET.get("status", "")

    priority_values = {choice[0] for choice in Task.PRIORITY_CHOICES}
    status_values = {choice[0] for choice in Task.STATUS_CHOICES}

    if priority in priority_values:
        tasks = tasks.filter(priority=priority)
    else:
        priority = ""

    if status in status_values:
        tasks = tasks.filter(status=status)
    else:
        status = ""

    paginator = Paginator(tasks, 5)  # Show 5 tasks per page
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "task_list.html",
        {
            "page_obj": page_obj,
            "priority_choices": Task.PRIORITY_CHOICES,
            "status_choices": Task.STATUS_CHOICES,
            "selected_priority": priority,
            "selected_status": status,
        },
    )


@login_required
def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task added successfully! 🎉')
            return redirect("tasks")

    else:
        form = TaskForm()

    return render(request, "add_task.html", {"form": form})


@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.info(request, 'Task updated successfully! ✏️')
            return redirect("task_details", pk=task.id)

    else:
        form = TaskForm(instance=task)
    return render(request, "update_task.html", {"form": form, "task": task})


@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    
    if request.method == "POST":
        task.delete()
        messages.error(request, 'Task deleted! 🗑️')
        return redirect("tasks")
    
    return render(request, "delete_task.html", {"task": task})


@login_required
def task_details(request, pk):
    task = get_object_or_404(Task, id=pk, user=request.user)
    return render(request, "task_details.html", {"task": task})
