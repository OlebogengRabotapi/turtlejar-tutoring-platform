from django.db import models
from django.contrib.auth.models import User

class Tutor(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    available_times = models.TextField()

    def __str__(self):
        return f"{self.name} - {self.subject}"

class Booking(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    time = models.DateTimeField()
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} booked {self.tutor.name} for {self.subject}"
