from django.urls import path
from students.views import home, student_details
from .import views

urlpatterns = [
    path('', home, name='home'),
    path('student_details/', views.student_details, name='student_details'),
]