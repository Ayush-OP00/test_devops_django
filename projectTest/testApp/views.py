from django.shortcuts import render, redirect, HttpResponse
<<<<<<< HEAD
from testApp.models import AppTable

=======
from testApp.models import appTable
>>>>>>> a31225436cb05cf12c4588c399cfafbb53a33028
# Create your views here.
def home(request):
    # return HttpResponse("Hello, World!")
    if request.method == 'POST':
<<<<<<< HEAD
        # make sure the form field names match what we read here
=======
>>>>>>> a31225436cb05cf12c4588c399cfafbb53a33028
        name = request.POST.get('name')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        file = request.FILES.get('file')

<<<<<<< HEAD
        # create the record using the variables, not literal strings
        AppTable.objects.create(name=name, mobile=mobile, email=email, file=file)
        return redirect("/")
    return render(request, 'home.html')

def profile(request):
    user_data = AppTable.objects.all()
    return render (request, 'profile.html', {'data' : user_data})
=======
        appTable.objects.create(name=name, mobile=mobile, email=email, file=file)
        return redirect('/')
    return render(request, 'home.html')
        

>>>>>>> a31225436cb05cf12c4588c399cfafbb53a33028


