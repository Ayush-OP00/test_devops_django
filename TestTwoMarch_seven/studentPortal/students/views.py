from django.shortcuts import render, redirect, HttpResponse
from students.models import studentTable

# Create your views here.
def home(request):
    # return HttpResponse ("Hello, World! This is the Home Page of Student Portal")
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        college = request.POST.get('college')
        branch = request.POST.get('branch')
        city = request.POST.get('city')

        studentTable.objects.create(name=name, email=email, college=college, branch=branch, city=city)
        return redirect('/')
    return render(request, 'home.html')