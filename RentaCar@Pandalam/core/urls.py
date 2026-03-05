from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('addvehicle/', views.addvehicle, name='addvehicle'),
    path('admin-managebooking/', views.admin_managebooking, name='admin_managebooking'),
    path('admindashboard/', views.admindashboard, name='admindashboard'),
    path('bookingForm/', views.bookingForm, name='bookingForm'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('managevehicleAdmin/', views.managevehicleAdmin, name='managevehicleAdmin'),
    path('registration/', views.registration, name='registration'),
    path('successbookingPage/', views.successbookingPage, name='successbookingPage'),
    path('user-mybooking/', views.user_mybooking, name='user_mybooking'),
    path('userdashboard/', views.userdashboard, name='userdashboard'),
    path('userprofile/', views.userprofile, name='userprofile'),
    path('vehicledetails/', views.vehicledetails, name='vehicledetails'),
]
