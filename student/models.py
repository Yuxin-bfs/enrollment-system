from django.db import models
from vendor.models import Event

# Create your models here.
class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.IntegerField(max_length=15)
    date_of_birth = models.DateField()


    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Enrollment(models.Model):
    STATUS_CHOICES = (
        ("pending", "pending"),
        ("confirmed", "confirmed"),
        ("cancelled", "cancelled"),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="enrollment")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="enrollment")
    enrollment_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    def __str__(self):
        return f"{self.student} enrolled in {self.event}"