from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


# ✅ Edit own profile
@login_required
def edit_profile(request):
    user = request.user

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()
        return redirect('dashboard')

    return render(request, 'edit_user.html', {'user': user})


# ✅ View all users (NO ADMIN CHECK)
@login_required
def all_users(request):
    users = User.objects.all()
    return render(request, 'all_users.html', {'users': users})


# ✅ Delete user (NO ADMIN CHECK)
@login_required
def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        user.delete()
        return redirect('all_users')

    return redirect('all_users')


# ✅ Edit any user (NO ADMIN CHECK)
@login_required
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()
        return redirect('all_users')

    return render(request, 'edit_user.html', {'user': user})


# ✅ Dashboard
@login_required
def dashboard(request):
    return render(request, 'dashboard.html', {
        'username': request.user.username,
        'email': request.user.email
    })


# ✅ Logout
def logout_view(request):
    logout(request)
    return redirect('login')


# ✅ Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


# ✅ Signup
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'signup.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'signup.html')