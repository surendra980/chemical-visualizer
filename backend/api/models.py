from django.db import models
from django.contrib.auth.models import User
import json


class Dataset(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='datasets')
    filename = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    total_count = models.IntegerField()
    avg_flowrate = models.FloatField()
    avg_pressure = models.FloatField()
    avg_temperature = models.FloatField()
    equipment_distribution = models.TextField()
    raw_data = models.TextField()

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.filename} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"

    def get_equipment_distribution(self):
        return json.loads(self.equipment_distribution)

    def get_raw_data(self):
        return json.loads(self.raw_data)
