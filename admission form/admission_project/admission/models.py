from django.db import models

class Admission(models.Model):
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=50)
    Admission_date = models.DateField()
    address = models.TextField()

    def __str__(self):
        return self.name