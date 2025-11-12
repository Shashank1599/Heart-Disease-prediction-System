"""predictingdiabetes URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf.urls import url,include


from django.conf.urls.static import static

from predictingdiabetes import settings
from doctors import views as doctors_views
from patients import views as patients_views
from predict_risk import views as predict_view
from django.contrib.staticfiles.urls import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    url('admin/', admin.site.urls),




    url(r'^$',patients_views.home, name="home"),
    url(r'^register$',patients_views.register, name="register"),
    url(r'^patientslogin',patients_views.patientslogin, name="patientslogin"),
    url(r'^myaccounts',patients_views.myaccounts, name="myaccounts"),
    url(r'^viewdoctor',patients_views.viewdoctor, name="viewdoctor"),
    url(r'^feedback',patients_views.feedback, name="feedback"),
    url(r'^checkBMI',patients_views.checkBMI, name="checkBMI"),
    #url(r'^checkdiabetes',patients_views.checkdiabetes, name="checkdiabetes"),
    url(r'^diabetesresult',patients_views.diabetesresult, name="diabetesresult"),
    url(r'^patientslogout',patients_views.patientslogout, name="patientslogout"),



    url(r'^adminlogin',doctors_views.adminlogin, name="adminlogin"),
    url(r'^patientsdetails',doctors_views.patientsdetails, name="patientsdetails"),
    url(r'^adddoctors',doctors_views.adddoctors, name="adddoctors"),
    url(r'^adminviewdoctors',doctors_views.adminviewdoctors, name="adminviewdoctors"),
    url(r'^patientsreviews',doctors_views.patientsreviews, name="patientsreviews"),
    url(r'^addtrainingdata',doctors_views.addtrainingdata, name="addtrainingdata"),
    url(r'^viewtrainngdata',doctors_views.viewtrainngdata, name="viewtrainngdata"),
    url(r'^predictiondiabetes',doctors_views.predictiondiabetes, name="predictiondiabetes"),
    url(r'^patientsresult',doctors_views.patientsresult, name="patientsresult"),
    url(r'^graph/(?P<chart_type>\w+)', doctors_views.graph, name="graph"),
    url(r'^viewappointment',doctors_views.viewappointment, name="viewappointment"),
    url(r'^adminlogout',doctors_views.adminlogout, name="adminlogout"),



    url(r'^PredictRisk$',predict_view.PredictRisk,name="PredictRisk")






]+ static(settings.MEDIA_URL, documents_root=settings.MEDIA_ROOT)
urlpatterns += staticfiles_urlpatterns()

