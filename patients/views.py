from django.shortcuts import render,redirect,get_object_or_404
from django.db.models import Count, Avg, Sum, F
from django.db.models import Q
from django.views.generic import DetailView,UpdateView,TemplateView
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from .models import UserRegistration

# Create your views here.
from patients.models import UserRegistration,Feeback_Model,Check_Diabetes,patientsappoinment
from doctors.models import Add_Doctors_Details
from predict_risk.models import Predictions


def home(request):
    if request.method=="POST":
        Name = request.POST.get('Name')
        Peopleemail = request.POST.get('Peopleemail')
        date = request.POST.get('date')
        Message = request.POST.get('Message')

        patientsappoinment.objects.create(Name=Name,Peopleemail=Peopleemail,date=date,Message=Message)
    return render(request,'patients/home.html')

def register(request):
    if request.method == "POST":
        userid = request.POST.get('userid')
        firstname = request.POST.get('firstname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        mobilenumber = request.POST.get('mobilenumber')
        dob = request.POST.get('dob')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        address = request.POST.get('address')

        UserRegistration.objects.create(userid=userid, firstname=firstname, email=email, password=password,mobilenumber=mobilenumber, dob=dob, age=age, gender=gender, address=address)
    return render(request,'patients/register.html')

def patientslogin(request):
    if request.method =="POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            check = UserRegistration.objects.get(email=email, password=password)
            request.session['userid'] = check.id
            return redirect('checkBMI')
        except:
            pass

    return render(request,'patients/patientslogin.html')

def myaccounts(request):
    name = request.session['userid']
    obj = UserRegistration.objects.get(id=name)
    if request.method == "POST":
        userid = request.POST.get('userid','')
        firstname = request.POST.get('firstname', '')
        email = request.POST.get('email', '')
        password = request.POST.get('password', '')
        mobilenumber = request.POST.get('mobilenumber', '')
        dob = request.POST.get('dob', '')
        age = request.POST.get('age','')
        gender = request.POST.get('gender','')
        address = request.POST.get('address','')

        obj = get_object_or_404(UserRegistration, id=name)
        obj.userid = userid
        obj.firstname = firstname
        obj.email = email
        obj.password = password
        obj.mobilenumber = mobilenumber
        obj.dob = dob
        obj.age = age
        obj.gender = gender
        obj.address = address
        obj.save(update_fields=["userid","firstname", "email", "password", "mobilenumber","dob","age","gender","address"])


    return render(request, 'patients/myaccounts.html',{'form':obj})

def viewdoctor(request):
    ted = Add_Doctors_Details.objects.all()
    return render(request, 'patients/viewdoctor.html',{'objects':ted})


def feedback(request):
    name = request.session['userid']
    Opj = UserRegistration.objects.get(id=name)
    if request.method == "POST":
        name = request.POST.get('name')
        diseasetype = request.POST.get('diseasetype')
        feedback = request.POST.get('feedback')
        stars1 = request.POST.get('stars1')

        Feeback_Model.objects.create(name=name, diseasetype=diseasetype, feedback=feedback,stars1=stars1)

    return render(request, 'patients/feedback.html',{'form':Opj})


def checkBMI(request):
    if request.method=="POST":
        height=request.POST.get('height')
        weight = request.POST.get('weight')
        a = b = None

        while not (a and b):
            try:
                a = float(weight)
                b = float(height)
            except ValueError:
                print("Invalid input")

        c = a / (b ** 2)
        print("Your BMI is: {0} and you are: ".format(c), end='')

        # conditions
        if (c < 16):
            print("severely underweight")

        elif (c >= 16 and c < 18.5):
            print("underweight")

        elif (c >= 18.5 and c < 25):
            print("Healthy")

        elif (c >= 25 and c < 30):
            print("overweight")

        elif (c >= 30):
            print("severely overweight")









    return render(request, 'patients/checkBMI.html')

'''

def checkdiabetes(request):
    username = request.session['userid']
    obj = UserRegistration.objects.get(id=username)
    Result = ''
    Result2 =''
    Objw = ''
    Normal = []
    Prediabetes = []
    T2Diabetes = []
    Result = 'Result'
    Result2 = 'Result2'

    if request.method == "POST":
        Numtimesprg = request.POST.get('Numtimesprg')
        Glucose = request.POST.get('Glucose')
        BloodPressureaftereat = request.POST.get('BloodPressureaftereat')
        BloodPressure = request.POST.get('BloodPressure')
        SkinThickness = request.POST.get('SkinThickness')
        Insulin = request.POST.get('Insulin')
        BMI = request.POST.get('BMI')
        DiPedFunc = request.POST.get('DiPedFunc')
        Age = request.POST.get('Age')
        Objw = Add_training_data.objects.filter(Q(Numtimesprg=Numtimesprg) & Q(Glucose=Glucose) & Q(BloodPressure=BloodPressure) & Q(SkinThickness=SkinThickness) & Q(BMI=BMI) & Q(DiPedFunc=DiPedFunc))


        if 'Glucose' in Glucose:
            startingpoint = Glucose.find('Glucose')
            a = Glucose[startingpoint:]
            endingPoint = a.find('')
            title = a[0:endingPoint]
            result = title[1:]

        for f in Glucose.split():
            if f in ('70','71','72','73','74','75','76','77','78','79','80','81','82','83','84','84','85','86','87','88','89','90','91','92','93','94','95','96','97','98','99','100',):
                Normal.append(f)
            elif f in ('101','102','103','104','105','106','107','108','109','110','111','112','113','114','115','116','117','118','119','120','121','122','123','124','125',):
                Prediabetes.append(f)
            else:
                T2Diabetes.append(f)
            if len(Normal) > len(Prediabetes):
                Result = 'Normal'
            elif len(Prediabetes) > len(Normal):
                Result = 'Yes Prediabetes'
            else:
                Result = 'T2Diabetes'

        if 'BloodPressureaftereat' in BloodPressureaftereat:
            startingpoint = BloodPressureaftereat.find('BloodPressureaftereat')
            a = BloodPressureaftereat[startingpoint:]
            endingPoint = a.find('')
            title = a[0:endingPoint]
            result = title[1:]

        for f in BloodPressureaftereat.split():
            if f in ('70','71','72','73','74','75','76','77','78','79','80','81','82','83','84','84','85','86','87','88','89','90','91','92','93','94','95','96','97','98','99','100','101','102','103','104','105','106','107','108','109','110','111','112','113','114','115','116','117','118','119','120','121','122','123','124','125','126','127','128','129','130','131','132','133','134','135','136','137','138','139',):
                Normal.append(f)
            elif f in ('140','141','142','143','144','145','146','147','148','149','150','151','152','153','154','155','156','157','158','159','160','161','162','163','167','168','169','170','171','172','172','173','174','175','176','177','178','179','180','181','182','183','184','185','186','187','188','189','190','191','192','193','194','195','196','197','198','199',):
                Prediabetes.append(f)
            else:
                T2Diabetes.append(f)
            if len(Normal) > len(Prediabetes):
                Result2 = 'Normal'
            elif len(Prediabetes) > len(Normal):
                Result2 = 'Yes Prediabetes'
            else:
                Result2 = 'T2Diabetes'

        Check_Diabetes.objects.create(username=obj,Numtimesprg=Numtimesprg, Glucose=Glucose,BloodPressureaftereat=BloodPressureaftereat, BloodPressure=BloodPressure,SkinThickness=SkinThickness, Insulin=Insulin, BMI=BMI, DiPedFunc=DiPedFunc,Age=Age,Result=Result,Result2=Result2)


    return render(request,'patients/checkdiabetes.html',{'objects':Objw})'''


def diabetesresult(request):
    name = request.session['userid']
    obj = Predictions.objects.filter(profile=name)



    return render(request,'patients/diabetesresult.html',{'objects':obj})


def patientslogout(request):
    return redirect('patientslogin')