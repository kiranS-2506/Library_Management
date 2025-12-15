from django.contrib import admin
from .models import CustomUser,BookIssue

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(BookIssue)