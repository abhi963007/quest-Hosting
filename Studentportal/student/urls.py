from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.student_login, name='student_login'),
    path('logout/', views.student_logout, name='student_logout'),
    path('home/', views.student_home, name='student_home'),
    path('add/', views.StudentCreateView.as_view(), name='student_add'),
    path('delete/<int:pk>/', views.StudentDeleteView.as_view(), name='student_delete'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
]