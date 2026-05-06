from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='booking/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('add-slot/', views.add_slot, name='add_slot'),
    path('add-turf/', views.add_turf, name='add_turf'),
    path('book/<int:slot_id>/', views.book_slot, name='book_slot'),
    path('cancel/<int:slot_id>/', views.cancel_booking, name='cancel_booking'),
]
