from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from Public.models import  Profile
from django.contrib.auth.models import User
from django.contrib import messages

# Create your views here.

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        role = request.POST.get('role', 'citizen')

        if not username or not email or not password or not confirm_password:
            messages.error(request, 'All fields are required.')
            return redirect('signup')

        if confirm_password != password:
            messages.error(request, 'Passwords do not match.')
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        Profile.objects.create(user=user, role=role, status='Approved')

        messages.success(request, 'Account created successfully.')
        return redirect('signin')

    return render(request, 'sign/signup.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Please enter both username and password.')
            return redirect('signin')

        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, 'Invalid username or password.')
            return redirect('signin')

        profile = getattr(user, 'profile', None)
        if profile is None:
            messages.error(request, 'Account profile is missing. Contact support.')
            return redirect('signin')

        if profile.status.lower() != 'approved':
            messages.error(request, 'Your account is not approved yet.')
            return redirect('signin')

        login(request, user)
        return redirect('dashboard')

    return render(request, 'sign/signin.html')