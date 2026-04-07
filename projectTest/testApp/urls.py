from django.urls import path
# from .import views

urlpatterns = [
    path('', home, name='home'),
    path('profile/', profile, name='profile'),
]