from django.db import models

# Create your models here.
<<<<<<< HEAD

class AppTable(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    email = models.CharField(max_length=100)
    file = models.FileField(upload_to='files/', null=True, blank=True)
=======
class appTable(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    email = models.EmailField(max_length=100)
    file = models.FileField(upload_to='files/', null=True, blank=True) 
>>>>>>> a31225436cb05cf12c4588c399cfafbb53a33028
