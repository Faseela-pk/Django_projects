from django.db import models

# Create your models here.
class usermodel(models.Model):
    username=models.CharField(max_length=100)
    age=models.IntegerField()
    place=models.CharField(max_length=100)

    def __str__(self):
        return self.username
    
class student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    email=models.EmailField(unique=True)
    course=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class product(models.Model):    
    name=models.CharField(max_length=150)
    description=models.TextField()
    price=models.DecimalField(max_digits=8, decimal_places=2)
    stock=models.IntegerField()

    def __str__(self):
        return self.name
    
class employee(models.Model):
    emp_id=models.CharField(unique=True)
    name=models.CharField(max_length=100)
    department=models.CharField(max_length=50)
    salary=models.FloatField()
    joining_date=models.DateField()

    def __str__(self):
        return self.name
    
