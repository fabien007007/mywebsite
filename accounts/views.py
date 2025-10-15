from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import UserRegisterForm, CustomForm

def home(request):
    return render(request, 'IMMODIT/home.html')

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'IMMODIT/register.html', {'form': form})

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid Username')
            return redirect('login')

        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, 'Invalid Password')
            return redirect('login')
        else:
            login(request, user)
            return redirect('home')

    return render(request, 'IMMODIT/login.html')

@login_required(login_url='login')
def user_form(request):
    if request.method == 'POST':
        form = CustomForm(request.POST)
        if form.is_valid():
            # Process form data here
            messages.success(request, 'Form submitted successfully!')
            return redirect('home')
    else:
        form = CustomForm()
    return render(request, 'IMMODIT/form.html', {'form': form})

def logout_page(request):
    from django.contrib.auth import logout
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('home')
