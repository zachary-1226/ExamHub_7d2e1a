from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import ExamForm

def login_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if username == "admin" and password == "admin123":
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid Login'})

    return render(request, 'login.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def fill_form(request):
    if request.method == 'POST':
        ExamForm.objects.create(
            full_name=request.POST['full_name'],
            course=request.POST['course'],
            year=request.POST['year'],
            address=request.POST['address'],
            phone_number=request.POST['phone_number']
        )
        return render(request, 'success.html')

    return render(request, 'form.html')