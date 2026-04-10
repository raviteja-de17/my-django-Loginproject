from django.shortcuts import render, redirect, get_object_or_404
from .models import UserProfile


# ─── SIGNUP ────────────────────────────────────────────────
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')

        if UserProfile.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        # ✅ Save ONLY to accounts_new_userprofile
        UserProfile.objects.create(
            username=username,
            email=email,
        )
        return redirect('/login/')

    return render(request, 'signup.html')


# ─── LOGIN ─────────────────────────────────────────────────
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')

        try:
            user = UserProfile.objects.get(username=username)
            request.session['user_id'] = user.id
            request.session['username'] = user.username
            request.session['email'] = user.email
            return redirect('/dashboard/')
        except UserProfile.DoesNotExist:
            return render(request, 'login.html', {'error': 'User not found'})

    return render(request, 'login.html')


# ─── LOGOUT ────────────────────────────────────────────────
def logout_view(request):
    request.session.flush()  # ✅ No Django auth needed
    return redirect('/login/')


# ─── DASHBOARD ─────────────────────────────────────────────
def dashboard(request):
    if 'user_id' not in request.session:  # ✅ Session check
        return redirect('/login/')
    return render(request, 'dashboard.html')


# ─── ALL USERS ─────────────────────────────────────────────
def all_users(request):
    if 'user_id' not in request.session:
        return redirect('/login/')

    users = UserProfile.objects.all()  # ✅ Only your clean table
    return render(request, 'all_users.html', {'users': users})


# ─── DELETE USER ───────────────────────────────────────────
def delete_user(request, user_id):
    if 'user_id' not in request.session:
        return redirect('/login/')

    if request.method == "POST":
        user = get_object_or_404(UserProfile, id=user_id)
        user.delete()  # ✅ Only deletes from your table

    return redirect('/users/')


# ─── EDIT USER ─────────────────────────────────────────────
def edit_user(request, user_id):
    if 'user_id' not in request.session:
        return redirect('/login/')

    user = get_object_or_404(UserProfile, id=user_id)

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()  # ✅ Updates your table only
        return redirect('/users/')

    return render(request, 'edit_user.html', {'user': user})


# ─── EDIT PROFILE ──────────────────────────────────────────
def edit_profile(request):
    if 'user_id' not in request.session:
        return redirect('/login/')

    user = get_object_or_404(UserProfile, id=request.session['user_id'])

    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()
        request.session['username'] = user.username
        request.session['email'] = user.email
        return redirect('/dashboard/')

    return render(request, 'edit_profile.html', {'user': user})