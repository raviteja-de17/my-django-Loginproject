from django.urls import path
from django.shortcuts import redirect
from .views import signup_view, login_view, dashboard, logout_view, all_users, delete_user, edit_user

urlpatterns = [
    path('', lambda request: redirect('login')),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logout_view, name='logout'),

    path('users/', all_users, name='all_users'),
    path('delete-user/<int:user_id>/', delete_user, name='delete_user'),
    path('edit-user/<int:user_id>/', edit_user, name='edit_user'),
]