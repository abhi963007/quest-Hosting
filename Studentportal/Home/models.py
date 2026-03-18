import email
from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Employee(models.Model):
    empname = models.CharField(max_length=50)
    phone = models.BigIntegerField()
    email = models.EmailField()
    date = models.DateField(null = True)
    class Meta:
        db_table = 'Mainemployees'

class Emp(models.Model):
    empname = models.CharField(max_length=50)
    phone = models.BigIntegerField()
    email = models.EmailField()
    date = models.DateField(null = True)
    class Meta:
        db_table = 'tblemployee'
class User(AbstractUser):
    phone=models.BigIntegerField(null=True)
    address=models.CharField(max_length=100,null=True)
    # profile_pic=models.ImageField(upload_to='profilepics/',null=True,blank=True)

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=20)
    email = models.EmailField()
    age = models.IntegerField()

    def __str__(self):
        return self.name
class StudentProfile(models.Model):
    course=models.CharField(max_length=50)
    duration=models.CharField(max_length=20)
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='student_profiles')