
from django.db import models

class student(models.Model):
    name = models.CharField(max_length=30)
    mobile = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.CharField(max_length=100)

    def __str__(self):
        return self.name