from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ("contractor", "Contratante"),
        ("worker", "Trabalhador"),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    city = models.CharField(max_length=100)