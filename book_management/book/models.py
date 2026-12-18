from django.db import models

# Create your models here.
from django.db import models
from datetime import date

class Book(models.Model):

    book_name = models.CharField(max_length=100)

    author = models.CharField(max_length=100)

    publisher = models.CharField(max_length=100)

    year = models.IntegerField()

    def __str__(self):
        return self.book_name
