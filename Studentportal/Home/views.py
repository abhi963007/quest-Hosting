from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView,DeleteView,UpdateView

from .forms import EmpForm

from .models import Employee,User,Student

# Create your views here.

def home(request):
    return render(request, 'home.html')

def hello(request):
    hai = "<h1>Hello Iam Abhiram</h1>"
    return HttpResponse(hai)

def wel(request):
    name = input("Enter your name: ")
    return render(request,'welcome.html', {'name': name})

def age(request,a):
    return render(request,'welcome.html', {'a': a})

def regEmp(request):
    if request.method == "POST":
        form = EmpForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Data Inserted")
        else:
            return HttpResponse("Form Invalid")
    else:
        form = EmpForm()

    return render(request, "regEmp.html", {"form": form})

def staics(request):
    return render(request,'mystatics.html')


def emp_list(request):
    emp  = Employee.objects.all()
    return render(request,'listEmp.html',{'data':emp})

def stud_reg(request):
    if request.method == "POST":
        Uname = request.POST.get('username')
        eml = request.POST.get('email')
        Fname = request.POST.get('firstname')
        Lname = request.POST.get('lastname')
        Num = request.POST.get('phone')
        addr = request.POST.get('address')
        pwd = request.POST.get('password')
        age = request.POST.get('age', 0)
        
        # Create User record
        user = User.objects.create_user(username=Uname, email=eml, first_name=Fname, last_name=Lname, phone=Num, address=addr, password=pwd)
        
        # Create Student record linked to User
        Student.objects.create(user=user, name=Fname + " " + Lname, email=eml, age=int(age) if age else 0)
        
        return HttpResponse("User Registered Successfully")
    return render(request,'stud_reg.html')
def set_session(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        request.session['username'] = username
        request.session['password'] = password
        return HttpResponse("Session set successfully")
    return render(request, 'set_ss.html')

def get_session(request):
    username = request.session.get('username')
    password = request.session.get('password')
    return render(request, 'get_session.html', {'username': username, 'password': password})

def shhs(request):
    print("hello session.......",request.session['username'])
    return HttpResponse("Hello session")

def delete_session(request):
    if 'username' in request.session:
        print("Username exists in session")
    if 'password' in request.session:
        print("Password exists in session")
    return HttpResponse("Session data deleted")
    

class StudentListView(ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'

class studentDeleteView(DeleteView):
    model = Student
    template_name = 'student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
