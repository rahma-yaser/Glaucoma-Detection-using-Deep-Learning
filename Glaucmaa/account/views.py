from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .helpers import send_forget_password_email
from .models import Profile
import uuid
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponseRedirect
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse

# Create your views here.


def login_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if not username or not password:
            messages.success(request,'Both Username and Password are required.')
            return redirect('login')
        user_obj = User.objects.filter(username=username).first()
        if user_obj is None:
            messages.success(request, "User not found!")
            return redirect('login')
        user = authenticate(username=username, password=password)
        if user is None:
            messages.success(request, 'Wrong Password!')
            return redirect('login')
        else:
            login(request, user)
            return redirect('home')
    else:
        return render(request, 'login.html')


def logout_user(request):
    logout(request)
    return redirect('home')


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']
        if User.objects.filter(username=username).first():
            messages.success(request, 'Username is already taken.')
            return redirect('register')
        if User.objects.filter(email=email).first():
            messages.success(request, 'This Email is already taken.')
            return redirect('register')
        if password1 != password2:
            messages.success(request, 'Both Passwords should be equal.')
            return redirect('register')
        else:
            User.objects.create_user(username=username, email=email, password=password1, is_active=True)
            return redirect('login')
    else:
        return render(request, 'Regis.html')


def forgetpass(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        if not User.objects.filter(username=username).first():
            messages.success(request, 'Username does not exist.')
            return redirect('password_reset')
        else:  
            profile = Profile()
            user_obj = User.objects.get(username=username)
            token = str(uuid.uuid4())
            print(user_obj)
            profile.User=user_obj
            profile.forget_password_token = token
            profile.save()
            send_forget_password_email(user_obj.email, token)
            return redirect('reset_done')
    else:
        return render(request, 'forget_password.html')

def reset_done(request):
        return render(request, 'reset_done.html', {})


def changepass(request, token):
    context = {}
    profile_obj = Profile.objects.filter(forget_password_token=token).first()
    
    context = {'user_id': profile_obj.User.id}
    if request.method == 'POST':
        new_password = request.POST.get('password1')
        confirm_password = request.POST.get('password2')
        user_id = request.POST.get('user_id')
        if user_id is None:
            messages.success(request, 'User ID is not found!')
            return redirect(f'/password_change/{token}')
        if new_password != confirm_password:
            messages.success(request, 'Both Passwords should be equal.')
            return redirect(f'/password_change/{token}')
        else:
            user_obj = User.objects.get(id=user_id)
            user_obj.set_password(new_password)
            user_obj.save()
            return redirect('password_reset_complete')

    return render(request, 'change_password.html', context)

def change_done(request):
     return render(request, 'password_reset_complete.html', {})
