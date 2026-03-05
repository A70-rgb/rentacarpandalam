from django.shortcuts import render

def about(request):
    return render(request, 'core/about.html', {'page': 'about'})

def addvehicle(request):
    return render(request, 'core/addvehicle.html', {'page': 'addvehicle'})

def admin_managebooking(request):
    return render(request, 'core/admin-managebooking.html', {'page': 'admin-managebooking'})

def admindashboard(request):
    return render(request, 'core/admindashboard.html', {'page': 'admindashboard'})

def bookingForm(request):
    return render(request, 'core/bookingForm.html', {'page': 'bookingForm'})

def contact(request):
    return render(request, 'core/contact.html', {'page': 'contact'})

def index(request):
    return render(request, 'core/index.html', {'page': 'index'})

def login(request):
    return render(request, 'core/login.html', {'page': 'login'})

def managevehicleAdmin(request):
    return render(request, 'core/managevehicleAdmin.html', {'page': 'managevehicleAdmin'})

def registration(request):
    return render(request, 'core/registration.html', {'page': 'registration'})

def successbookingPage(request):
    return render(request, 'core/successbookingPage.html', {'page': 'successbookingPage'})

def user_mybooking(request):
    return render(request, 'core/user-mybooking.html', {'page': 'user-mybooking'})

def userdashboard(request):
    return render(request, 'core/userdashboard.html', {'page': 'userdashboard'})

def userprofile(request):
    return render(request, 'core/userprofile.html', {'page': 'userprofile'})

def vehicledetails(request):
    return render(request, 'core/vehicledetails.html', {'page': 'vehicledetails'})

