from django.shortcuts import render, redirect, HttpResponse
from testApp.models import AppTable

# Create your views here.
def home(request):
    # return HttpResponse("Hello, World!")
    if request.method == 'POST':
        # make sure the form field names match what we read here
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        file = request.FILES.get('file')

        # create the record using the variables, not literal strings
        AppTable.objects.create(name=name, mobile=mobile, email=email, file=file)
        return redirect("/")
    return render(request, 'home.html')

def profile(request):
    user_data = AppTable.objects.all()
    return render (request, 'profile.html', {'data' : user_data})


