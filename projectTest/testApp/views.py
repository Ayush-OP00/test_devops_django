from django.shortcuts import render, redirect, HttpResponse
from testApp.models import appTable
# Create your views here.
def home(request):
    # return HttpResponse("Hello, World!")
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        file = request.FILES.get('file')

        appTable.objects.create(name=name, mobile=mobile, email=email, file=file)
        return redirect('/')
    return render(request, 'home.html')
        



