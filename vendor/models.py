from django.db import models

class Event(models.Model):
    event_name                = models.CharField(max_length=255)
    event_date                = models.DateField()
    event_description         = models.TextField()
    registration_closing_date = models.DateField()
    registration_fees         = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.event_name