
from django.db import models

class Event(models.Model):
    event_name = models.CharField(max_length=200)
    description = models.TextField()
    event_date = models.DateField()
    event_time = models.TimeField()
    location = models.CharField(max_length=200)
    available_seats = models.PositiveIntegerField()

    def __str__(self):
        return self.event_name

class Registration(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='registrations'
    )
    student_name = models.CharField(max_length=150)
    student_email = models.EmailField()
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.event.event_name}"
