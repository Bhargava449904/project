from django.db import models

# Create your models here.

class authentication(models.Model):
    username=models.CharField(max_length=50, unique=True)
    password=models.CharField(max_length=80,unique=True)
    mobile=models.CharField(max_length=10,unique=True)
    email=models.EmailField(max_length=50,unique=True)
