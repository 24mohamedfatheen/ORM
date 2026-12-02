# Ex02 Django ORM Web Application
## Date: 30/11/26

## AIM
To develop a Django application to manage an online food delivery platform like Zomato/Swiggy using Object Relational Mapping (ORM). 

## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Detect changes and create migration files that describe how to modify the database schema

### STEP 5:
Execute the migration files and update the database schema to match your Django models

### STEP 6:
Create a superuser with full access rights to all models and data through the admin interface.

### STEP 7:
Apply the migration files of the created app to the database

### STEP 8:
Execute Django admin using localhost and create details for 10 entries

## PROGRAM
```
admin.py 

from django.contrib import admin
from .models import Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ("restaurant_id", "name", "cuisine", "location", "rating")


models.py
from django.db import models


class Restaurant(models.Model):
    restaurant_id = models.IntegerField()
    name = models.CharField(max_length=100)
    cuisine = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    rating = models.FloatField()

    def __str__(self):
        return self.name
```


## OUTPUT
![Django Admin Output](Screenshot%202026-11-30%20135845-1.png)


## RESULT
Thus the program for online food delivery platform using ORM hss been executed successfully.
