from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import datetime



# Create your models here.
class Patient(models.Model):
    name = models.TextField(max_length=100,null=False,blank=False)
    age = models.CharField(max_length=3,null=False,blank=False)
    dateandtime = models.DateTimeField(default=datetime.now)
    accurecy = models.FloatField()
    result = models.TextField(max_length=150)
    image = models.ImageField(upload_to='Eye_Images/%y/%m/%d', null=False, blank=False)
    Doctor = models.ForeignKey(User, on_delete=models.CASCADE)
