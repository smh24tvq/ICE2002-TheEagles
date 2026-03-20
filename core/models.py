from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


# Create your models here.
class RockCannon(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    date_added = models.DateTimeField(default=timezone.now)
    number_of_holes = models.IntegerField(default=0)
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

class RockCannonImages(models.Model):
    post = models.ForeignKey(RockCannon, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='RockCannonImages')


    # Create a save method that trims the images to a certain size. Size unknown at the moment