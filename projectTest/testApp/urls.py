from django.urls import path
from testApp.views import home, profile
# from .import views

urlpatterns = [
    path('', home, name='home'),
    path('profile/', profile, name='profile'),
]