from django.db import models

# Create your models here.

class Add_Doctors_Details(models.Model):

    doctorID = models.CharField(max_length=100)
    doctorname = models.CharField(max_length=100)
    doctoraddress = models.CharField(max_length=500)
    mobileno = models.CharField(max_length=20)
    emailid = models.CharField(max_length=100)
    doctorage = models.IntegerField()
    doctorgender = models.CharField(max_length=100)
    speciality = models.CharField(max_length=200)




class predicting_value(models.Model):
    kneighborstraing = models.CharField(max_length=1000)
    decisiontree = models.CharField(max_length=1000)
    randomtesting = models.CharField(max_length=1000)
    svmtrining = models.CharField(max_length=1000)




class Addtrainingdatas(models.Model):
    age= models.IntegerField()
    sex= models.IntegerField()
    cp= models.IntegerField()
    trestbps= models.IntegerField()
    chol= models.IntegerField()
    fbs= models.IntegerField()
    restecg= models.IntegerField()
    thalach= models.IntegerField()
    exang= models.IntegerField()
    oldpeak= models.CharField(max_length=200)
    slope = models.IntegerField()
    ca= models.IntegerField()
    thal = models.IntegerField()
    num = models.IntegerField()























