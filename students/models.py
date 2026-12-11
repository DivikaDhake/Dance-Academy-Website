from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    age = models.IntegerField()
    style = models.CharField(max_length=50)
    date = models.DateField()
    state = models.CharField(max_length=50)
    email = models.EmailField(default='noemail@example.com')

    def __str__(self):
        return self.name


class AcademyDetails(models.Model):
    pricing = models.TextField(blank=True)
    address = models.CharField(max_length=250, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)

    def __str__(self):
        return 'Academy details'


class Coach(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return self.name
