from django.db import models
from django.contrib.auth.models import User

#our models here.

class StressResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    stress_level = models.CharField(max_length=50)
    suggestion = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.stress_level}"