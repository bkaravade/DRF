from django.db import models

# Create your models here.

class Person(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name
    

class Students(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=35)
    std = models.IntegerField()
    roll_number = models.IntegerField(unique=True)


    def __str__(self):
        return self.name    
