from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('RegEmp/', views.regEmp, name='regEmp'),
    path('mystatic/', views.staics, name='staics'),
    path('list/', views.emp_list, name='emp_list'),
    path('studreg/', views.stud_reg, name='stud_reg'),
    path('students/', views.StudentListView.as_view(), name='student_list'),
    path('student/delete/<int:pk>/', views.studentDeleteView.as_view(), name='student_delete'),
    path('set_session/', views.set_session, name='set_session'),
    path('get_session/', views.get_session, name='get_session'),
    path('delete_session/', views.delete_session, name='delete_session'),
    path('shhs/', views.shhs, name='shhs'),
]
