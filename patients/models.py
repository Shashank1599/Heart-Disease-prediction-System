from tkinter import CASCADE
from django.db import models

# Create your models here.

class UserRegistration(models.Model):
    userid = models.CharField(max_length=50)
    firstname = models.CharField(max_length=300)
    email = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    mobilenumber = models.CharField(max_length=20)
    dob = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100)
    address = models.CharField(max_length=100)


class Feeback_Model(models.Model):
    name = models.CharField(max_length=50)
    diseasetype = models.CharField(max_length=50)
    feedback = models.CharField(max_length=500, blank=True, null=True)
    stars1 = models.CharField(max_length=20)


class Check_Diabetes(models.Model):
    username = models.ForeignKey(UserRegistration,on_delete=models.CASCADE,)
    Numtimesprg = models.IntegerField()
    Glucose = models.IntegerField()
    BloodPressure = models.IntegerField()
    BloodPressureaftereat = models.IntegerField()
    SkinThickness = models.IntegerField()
    Insulin = models.IntegerField()
    BMI = models.CharField(max_length=200)
    DiPedFunc= models.CharField(max_length=200)
    Age = models.IntegerField()
    Result = models.CharField(max_length=200)
    Result2 = models.CharField(max_length=200)


class patientsappoinment(models.Model):
    Name = models.CharField(max_length=200)
    Peopleemail = models.EmailField(max_length=70,blank=True, null= True, unique= True)
    date = models.DateTimeField()
    Message = models.CharField(max_length=200)
