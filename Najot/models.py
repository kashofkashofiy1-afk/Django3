from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class Group(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Student(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    birth_date = models.DateField()
    passport = models.CharField(max_length=20, null=True, blank=True)
    gender = models.CharField(max_length=10, null=True, blank=True)
    status = models.CharField(max_length=20, default='Faol')
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='students/', null=True, blank=True)

    def __str__(self):
        return self.full_name


class EmailCode(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='verification_codes')
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_activated = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.created_at + timedelta(minutes=5)

    def __str__(self):
        return f"{self.user.username} uchun kod: {self.code}"