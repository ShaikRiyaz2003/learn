from django.db import models

# Create your models here.

class Note(models.Model):
    title = models.CharField(max_length = 200)
    text = models.TextField()
    # likes = models.IntegerField(default = 0)
    likes = models.PositiveIntegerField(default = 0)
    created_at = models.DateTimeField(auto_now_add=True)
    
