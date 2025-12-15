from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

# Create your models here.

class UserRole(models.TextChoices):
        ADMIN = "admin", "Admin"
        LIBRARIAN = "librarian", "Librarian"
        STUDENT = "student", "Student"



class CustomUser(AbstractUser):
        id = models.UUIDField(primary_key = True,default = uuid.uuid4,editable=False)
        full_name = models.CharField(max_length=100, null=True, blank=True)
        mobile = models.CharField(max_length=15)
        role = models.CharField(max_length=20, choices=UserRole.choices,default=UserRole.STUDENT)


        def __str__(self):
              return self.email



class Book(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    quantity = models.IntegerField(default=5)

    def __str__(self):
        return self.title
    

class BookIssue(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    is_issued = models.BooleanField(default=False)     
    is_returned = models.BooleanField(default=False) 

    def __str__(self):
        return f"{self.user} - {self.book}"