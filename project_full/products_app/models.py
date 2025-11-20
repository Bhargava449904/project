from django.db import models

# Create your models here.
class products(models.Model):
    title=models.CharField(max_length=50)
    price=models.IntegerField()
    description=models.CharField(max_length=150)
    category=models.CharField(max_length=20)
    image=models.URLField()