from django.db import models
from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    ROLE_CHOICES = (
        ("ADMIN", "Admin"),
        ("STUDENT", "Student"),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="STUDENT")
class Result(models.Model):
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={"role": "STUDENT"}
    )
    subject = models.CharField(max_length=100)
    marks = models.FloatField()
    @property
    def grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        return "F"

    def __str__(self):
        return f"{self.student.username} - {self.subject}"