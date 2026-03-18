from django.shortcuts import render, redirect
from django.views.generic import CreateView, DeleteView
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from Home.models import Student, User, StudentProfile
from .forms import StudentLoginForm

# Create your views here.

class StudentCreateView(CreateView):
    model = Student
    fields = ['name', 'email', 'age']
    template_name = 'student_form.html'
    success_url = '/students/'

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'student_confirm_delete.html'

@login_required(login_url='student_login')
def edit_profile(request):
    if request.method == 'POST':
        course = request.POST.get('course')
        duration = request.POST.get('duration')

        student_profile, created = StudentProfile.objects.get_or_create(user=request.user)
        student_profile.course = course
        student_profile.duration = duration
        student_profile.save()
        return redirect('edit_profile')
    return render(request, 'edit_profile.html')

def student_login(request):
    if request.user.is_authenticated:
        return redirect('edit_profile')
    
    if request.method == 'POST':
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('edit_profile')
            else:
                form.add_error(None, 'Invalid username or password')
    else:
        form = StudentLoginForm()
    
    return render(request, 'login.html', {'form': form})

def student_logout(request):
    logout(request)
    return redirect('student_login')

@login_required(login_url='student_login')
def student_home(request):
    return render(request, 'home.html')