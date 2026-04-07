from django.db import models

# Create your models here.

class AppTable(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=10)
    email = models.CharField(max_length=100)
    file = models.FileField(upload_to='files/', null=True, blank=True)
