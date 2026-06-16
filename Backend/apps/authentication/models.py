from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

USER_ROLE_CHOICES = [
    ('admin', 'Admin'),
    ('user', 'User'),
    ('operator', 'Operator')
]


class User(AbstractUser):
    username = models.CharField(max_length=255, unique=True)
    user_role = models.CharField(max_length=255, choices=USER_ROLE_CHOICES)


    def __str__(self):
        return self.username