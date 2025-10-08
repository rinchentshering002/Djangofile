from django.db import models

# Create your models here.
class Student(models.Model):  # ✅ capital M in 'models.Model'
    name = models.CharField(max_length=50)
    studentID = models.CharField(max_length=8)  # ✅ max_length must be > 0
    age = models.IntegerField()
