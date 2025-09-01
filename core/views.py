from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method =="POST":
        username = request.POST['username']
        password = request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,'You are logged in')
            return redirect('home')
        else:
            messages.error(request,'Invalid credentials.')
            return redirect('login')

    else:
        return render(request, 'core/login.html')
def register_view(request):
    if request.method =="POST":
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']
        if(password != password2):
            messages.error(request,"passwords do not match")
            return redirect('register')
        if(User.objects.filter(username=username).exists()):
            messages.error(request,"User already exists")
            return redirect('register')
        User.objects.create_user(username=username,password=password)
        messages.success(request,"Account created successfully. Please login.")
        return redirect('login')

        dd('')
    return render(request, 'core/register.html')

@login_required
def home_view(request):
    return render(request, 'core/home.html')

@login_required
def logout_view(request):
    logout(request)
    messages.success(request,"You have logged out.")
    return redirect('login')


# Create your views here.
