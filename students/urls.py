from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('thank_you/', views.thank_you, name='thank_you'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('manage_students/', views.AdminLogin.as_view(), name='admin_login'),
    path('management/', views.dashboard, name='dashboard'),
    path('students_list/', views.manage_students, name='students_list'),
    path('management/students/<int:pk>/edit/', views.edit_student, name='edit_student'),
    path('delete_student/<int:pk>/', views.delete_student, name='delete_student'),
    path('management/pricing/', views.pricing, name='pricing'),
    path('management/contact/', views.manage_contact, name='manage_contact'),
    path('management/coaches/', views.manage_coaches, name='manage_coaches'),
    path('management/coaches/add/', views.edit_coach, name='add_coach'),
    path('management/coaches/<int:pk>/edit/', views.edit_coach, name='edit_coach'),
    path('management/coaches/<int:pk>/delete/', views.delete_coach, name='delete_coach'),
    path('management/password/', views.admin_required(views.AdminPasswordChange.as_view()), name='password_change'),
    path('logout/', views.admin_logout, name='admin_logout'),
]
