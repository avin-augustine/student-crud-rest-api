from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=30,blank=False,null=False)
    email = models.EmailField()
    number = models.CharField(max_length=10)
    gender = models.CharField(max_length=20,blank=False,null=False)

    def __str__(self):
        return self.name

