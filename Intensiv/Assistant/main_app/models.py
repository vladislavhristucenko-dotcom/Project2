from django.db import models


class VoiceCommands(models.Model):
    keyword = models.CharField(max_length=100)
    answer = models.TextField()

