from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):

    tasks = Task.objects.filter(user=request.user, completed=False)
    completed = Task.objects.filter(user=request.user, completed=True)

    if request.method == "POST":
        title = request.POST.get("title")
        priority = request.POST.get("priority")

        Task.objects.create(
            user=request.user,
            title=title,
            priority=priority
        )

        return redirect("dashboard")

    return render(request, "tasks/dashboard.html",
                  {"tasks": tasks, "completed": completed})


def complete_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect("dashboard")


def delete_task(request, id):
    Task.objects.get(id=id).delete()
    return redirect("dashboard")
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect

def signup(request):

    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")

    else:
        form = UserCreationForm()

    return render(request, "tasks/signup.html", {"form": form})