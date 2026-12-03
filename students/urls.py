
from django.urls import path
from . import views

urlpatterns = [
    # Existing Admin/Student CRUD
    path('', views.student_list, name='student_list'),
    path('add/', views.student_create, name='student_create'),
    path('edit/<int:pk>/', views.student_update, name='student_update'),
    path('delete/<int:pk>/', views.student_delete, name='student_delete'),

    # Student Portal
    path('login/', views.student_login, name='student_login'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('profile/edit/', views.student_edit_profile, name='student_edit_profile'),
    path('logout/', views.student_logout, name='student_logout'),
]
