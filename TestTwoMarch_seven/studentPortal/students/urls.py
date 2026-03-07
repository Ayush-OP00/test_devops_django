from django.urls import path
from students.views import home

urlpattern = [
    path('home/', home, name='home'),
]