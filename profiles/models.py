# profiles/models.py
from django.db import models
from users.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profession = models.CharField(max_length=100)
    bio = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=2)