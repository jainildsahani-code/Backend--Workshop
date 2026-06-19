from django.urls import path
from . import views

urlpatterns = [
    path('',views.homepageview),
    path('about',views.aboutpageview),
    path('home',views.homepageview),
    path('contact',views.contactpageview),
    path('shop',views.shoppageview),
    path('contactprocess',views.contactprocess),
    path('result',views.result),
    path('savesession',views.savesessiondata),
    path('deletesession',views.deletesession),
    path('getsession',views.getsessiondata),  
    path('loginpage',views.loginpage),
    path('loginprocess',views.loginprocess),
    path('dashboard',views.dashboard),
    path('logout',views.logout),
    path('mail',views.mailsenddemo),
    path('contactview',views.contactpageview),
    path('process',views.mailsendprocess),
    path('add',views.addstudent),
    path('addstudentprocess',views.addstudentprocess),
    path('display', views.display, name='display'),
    path('delete-student/<int:id>/', views.delete_student),
    

]