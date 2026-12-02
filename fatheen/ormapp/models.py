from django.db import models


class Restaurant(models.Model):
    restaurant_id = models.IntegerField()
    name = models.CharField(max_length=100)
    cuisine = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    rating = models.FloatField()

    def __str__(self):
        return self.name