from django.contrib import admin

# Register your models here.

from . import models

admin.site.register(models.Car)

admin.site.register(models.Application)

admin.site.register(models.CalculatorHistory)