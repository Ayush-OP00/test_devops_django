from django.shortcuts import render, redirect, HttpResponse
from students.models import studentTable

# Create your views here.
def home(request):
    # return HttpResponse ("Hello, World! This is the Home Page of Student Portal")

    user_data = studentTable.objects.all() #SELECT * FROM studentTable
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        college = request.POST.get('college')
        branch = request.POST.get('branch')
        city = request.POST.get('city')

        #This is the ORM: 
        studentTable.objects.create(name=name, email=email, college=college, branch=branch, city=city)
        return redirect('/')
    
     #json -> {}
    # data_front = {'data' : user_data} #this is the DICTIONARY created as "data_front"
    return render (request, 'home.html')  #declared the dictionary in the return command itself
def student_details(request):
    user_data = studentTable.objects.all()
    return render (request, 'studentDetails.html', {'data' : user_data})
