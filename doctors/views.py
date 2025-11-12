from django.shortcuts import render,redirect
from django.db.models import Count
from django.contrib.auth import authenticate, login
from django.contrib import messages
from decouple import config

# Create your views here.
from patients.models import UserRegistration,Feeback_Model,Check_Diabetes,patientsappoinment
from doctors.models import Add_Doctors_Details,Addtrainingdatas,predicting_value
from predict_risk.models import Predictions

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.cm import rainbow

import warnings
warnings.filterwarnings('ignore')

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier













def adminlogin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Use environment variables for admin credentials
        admin_username = config('ADMIN_USERNAME', default='admin')
        admin_password = config('ADMIN_PASSWORD', default='admin123')
        
        if username == admin_username and password == admin_password:
            # Store admin session
            request.session['admin_logged_in'] = True
            request.session['admin_username'] = username
            return redirect('patientsdetails')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'admins/adminlogin.html')

def admin_required(view_func):
    """Decorator to check if admin is logged in"""
    def wrapper(request, *args, **kwargs):
        if not request.session.get('admin_logged_in'):
            return redirect('adminlogin')
        return view_func(request, *args, **kwargs)
    return wrapper

def admin_logout(request):
    """Admin logout function"""
    request.session.flush()
    return redirect('adminlogin')

@admin_required
def patientsdetails(request):
    ted = UserRegistration.objects.all()
    return render(request, 'admins/patientsdetails.html',{'objects':ted})

@admin_required
def adddoctors(request):
    if request.method=="POST":
        doctorID = request.POST.get('doctorID')
        doctorname = request.POST.get('doctorname')
        doctoraddress = request.POST.get('doctoraddress')
        mobileno = request.POST.get('mobileno')
        emailid = request.POST.get('emailid')
        doctorage = request.POST.get('doctorage')
        doctorgender = request.POST.get('doctorgender')
        speciality = request.POST.get('speciality')


        Add_Doctors_Details.objects.create(doctorID=doctorID,doctorname=doctorname,doctoraddress=doctoraddress,mobileno=mobileno,emailid=emailid,doctorage=doctorage,doctorgender=doctorgender,speciality=speciality)



    return render(request,'admins/adddoctors.html')

@admin_required
def adminviewdoctors(request):
    Opj = Add_Doctors_Details.objects.all()
    return render(request, 'admins/adminviewdoctors.html',{'objects':Opj})

@admin_required
def patientsreviews(request):
    Opj = Feeback_Model.objects.all()
    return render(request, 'admins/patientsreviews.html',{'objects':Opj})

def addtrainingdata(request):


    Result = ''
    Normal = []
    Prediabetes = []
    T2Diabetes = []
    Result = 'Result'

    if request.method=="POST":
        age = request.POST.get('age')
        sex = request.POST.get('sex')
        cp = request.POST.get('cp')
        trestbps = request.POST.get('trestbps')
        chol = request.POST.get('chol')
        fbs = request.POST.get('fbs')
        restecg = request.POST.get('restecg')
        thalach = request.POST.get('thalach')
        exang = request.POST.get('exang')
        oldpeak =request.POST.get('oldpeak')
        slope = request.POST.get('slope')
        ca = request.POST.get('ca')
        thal = request.POST.get('thal')
        num = request.POST.get('num')





        Addtrainingdatas.objects.create(age=age,sex=sex,cp=cp,trestbps=trestbps,chol=chol,fbs=fbs,restecg=restecg,thalach=thalach,exang=exang,oldpeak=oldpeak,slope=slope,ca=ca,thal=thal,num=num)



    return render(request,'admins/addtrainingdata.html')

def viewtrainngdata(request):
    Opj=Addtrainingdatas.objects.all()
    return render(request, 'admins/viewtrainngdata.html', {'objects': Opj})

def predictiondiabetes(request):

    dataset = pd.read_csv('heart.csv')

    dataset.info()
    dataset.describe()

    rcParams['figure.figsize'] = 20, 14
    plt.matshow(dataset.corr())
    plt.yticks(np.arange(dataset.shape[1]), dataset.columns)
    plt.xticks(np.arange(dataset.shape[1]), dataset.columns)
    plt.colorbar()
    plt.show()

    dataset.hist()

    rcParams['figure.figsize'] = 8, 6
    plt.bar(dataset['target'].unique(), dataset['target'].value_counts(), color=['red', 'green'])
    plt.xticks([0, 1])
    plt.xlabel('Target Classes')
    plt.ylabel('Count')
    plt.title('Count of each Target Class')
    plt.show()

    dataset = pd.get_dummies(dataset, columns=['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal'])

    standardScaler = StandardScaler()
    columns_to_scale = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
    dataset[columns_to_scale] = standardScaler.fit_transform(dataset[columns_to_scale])

    y = dataset['target']
    X = dataset.drop(['target'], axis=1)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=0)

    knn_scores = []
    for k in range(1, 21):
        knn_classifier = KNeighborsClassifier(n_neighbors=k)
        knn_classifier.fit(X_train, y_train)
        knn_scores.append(knn_classifier.score(X_test, y_test))

    plt.plot([k for k in range(1, 21)], knn_scores, color='red')

    for i in range(1, 21):
        plt.text(i, knn_scores[i - 1], (i, knn_scores[i - 1]))
    plt.xticks([i for i in range(1, 21)])
    plt.xlabel('Number of Neighbors (K)')
    plt.ylabel('Scores')
    plt.title('K Neighbors Classifier scores for different K values')
    plt.show()

    print("The score for K Neighbors Classifier is {}% with {} nieghbors.".format(knn_scores[7] * 100, 8))
    kneighbors = (" {}% with {} nieghbors.".format(knn_scores[7] * 100, 8))

    svc_scores = []
    kernels = ['linear', 'poly', 'rbf', 'sigmoid']
    for i in range(len(kernels)):
        svc_classifier = SVC(kernel=kernels[i])
        svc_classifier.fit(X_train, y_train)
        svc_scores.append(svc_classifier.score(X_test, y_test))

    colors = rainbow(np.linspace(0, 1, len(kernels)))

    for i in range(len(kernels)):
        plt.text(i, svc_scores[i], svc_scores[i])
    plt.xlabel('Kernels')
    plt.ylabel('Scores')
    plt.title('Support Vector Classifier scores for different kernels')
    plt.show()

    print("The score for Support Vector Classifier is {}% with {} kernel.".format(svc_scores[0] * 100, 'linear'))
    supportvector = (" {}% with {} kernel.".format(svc_scores[0] * 100, 'linear'))

    dt_scores = []
    for i in range(1, len(X.columns) + 1):
        dt_classifier = DecisionTreeClassifier(max_features=i, random_state=0)
        dt_classifier.fit(X_train, y_train)
        dt_scores.append(dt_classifier.score(X_test, y_test))

    plt.plot([i for i in range(1, len(X.columns) + 1)], dt_scores, color='green')

    for i in range(1, len(X.columns) + 1):
        plt.text(i, dt_scores[i - 1], (i, dt_scores[i - 1]))
    plt.xticks([i for i in range(1, len(X.columns) + 1)])
    plt.xlabel('Max features')
    plt.ylabel('Scores')
    plt.title('Decision Tree Classifier scores for different number of maximum features')
    plt.show()

    print("The score for Decision Tree Classifier is {}% with {} maximum features.".format(dt_scores[17] * 100,[2, 4, 18]))
    decisiontree =(" {}% with {} maximum features.".format(dt_scores[17] * 100,[2, 4, 18]))

    rf_scores = []
    estimators = [10, 100, 200, 500, 1000]
    for i in estimators:
        rf_classifier = RandomForestClassifier(n_estimators=i, random_state=0)
        rf_classifier.fit(X_train, y_train)
        rf_scores.append(rf_classifier.score(X_test, y_test))

    colors = rainbow(np.linspace(0, 1, len(estimators)))
    plt.bar([i for i in range(len(estimators))], rf_scores, color=colors, width=0.8)

    for i in range(len(estimators)):
        plt.text(i, rf_scores[i], rf_scores[i])
    plt.xlabel('Number of estimators')
    plt.ylabel('Scores')
    plt.title('Random Forest Classifier scores for different number of estimators')
    plt.show()

    print("The score for Random Forest Classifier is {}% with {} estimators.".format(rf_scores[1] * 100, [100, 500]))
    randomforest =(" {}% with {} estimators.".format(rf_scores[1] * 100, [100, 500]))


    predicting_value.objects.create(kneighborstraing=kneighbors,decisiontree=decisiontree,randomtesting=randomforest,svmtrining=supportvector)

    ted = predicting_value.objects.filter(id=2)

    return render(request, 'admins/predictiondiabetes.html',{'objects': ted})

def patientsresult(request):

    obj = Predictions.objects.all()



    return render(request,'admins/patientsresult.html',{'objects':obj})

def graph(request,chart_type):
    chart = Check_Diabetes.objects.values('Result').annotate(dcount=Count('Result')).order_by('-dcount')

    return render(request,'admins/graph.html', {'form':chart, 'chart_type':chart_type})

def viewappointment(request):
    ted = patientsappoinment.objects.all()

    return render(request,'admins/viewappointment.html',{'objects':ted})


def adminlogout(request):
    return redirect('adminlogin')




