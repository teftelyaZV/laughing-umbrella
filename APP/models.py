from django.db import models

class User(models.Model):
    FullName = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    birth_date = models.DateField()
    password = models.CharField(max_length=128)
    Category = models.ForeignKey('Category', on_delete=models.CASCADE)
    is_superuser = models.BooleanField(default=False)

class Category(models.Model):
    name = models.CharField(max_length=100)