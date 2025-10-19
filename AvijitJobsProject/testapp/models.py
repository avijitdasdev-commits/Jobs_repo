from django.db import models

# Create your models here.
class Hydjobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=50)
    title = models.CharField(max_length=50)
    eligibility = models.CharField(max_length=100, default="Any Graduate")
    address = models.CharField(max_length=50)
    email = models.EmailField()
    phoneno = models.BigIntegerField()
class Bangjobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=30)
    title = models.CharField(max_length=50)
    eligibility = models.CharField(max_length=100, default="Any Graduate")
    address = models.CharField(max_length=30)
    email = models.EmailField()
    phoneno = models.BigIntegerField()
class Punejobs(models.Model):
    date = models.DateField()
    company = models.CharField(max_length=30)
    title = models.CharField(max_length=60)
    eligibility = models.CharField(max_length=100, default="Any Graduate")
    address = models.CharField(max_length=30)
    email = models.EmailField()
    phoneno = models.BigIntegerField()

