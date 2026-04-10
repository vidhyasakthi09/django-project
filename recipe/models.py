from django.db import models

class Recipe(models.Model):
    food_name = models.CharField(max_length=200)
    ingredients = models.TextField()
    steps = models.TextField()
    audio_file = models.FileField(upload_to='audio/', null=True, blank=True)

    def __str__(self):
        return self.food_name