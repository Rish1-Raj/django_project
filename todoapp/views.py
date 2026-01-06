from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Task
from .forms import RegisterForm


@login_required(login_url='login')
def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        if title:
            Task.objects.create(
                user=request.user,
                title=title
            )
        return redirect('home')

    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "index.html", {'tasks': tasks})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, "register.html", {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def delete_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)
    task.delete()
    return redirect('home')


@login_required(login_url='login')
def toggle_task(request, id):
    task = get_object_or_404(Task, id=id, user=request.user)
    task.competed = not task.competed
    task.save()
    return redirect('home')
