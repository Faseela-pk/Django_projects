from django.contrib import admin
from .models import *
from .models import student

# Register your models here.

admin.site.register(usermodel)
admin.site.register(student)
admin.site.register(product)