from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Task(models.Model):
    STATUS_CHOICES  = [
        ("Completed", "Completed"),
         ("Pending", "Pending")
    ]

    PRIORITY_CHOICES = [
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High")
    ]


    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default="Pending")
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES, default="Medium")
    due_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.title