from django.db import models

# Create your models here.

class School(models.Model):
    name       = models.CharField(max_length=200)
    address    = models.TextField()
    city       = models.CharField(max_length=100)
    state      = models.CharField(max_length=100)
    contact    = models.CharField(max_length=15)
    image      = models.ImageField(upload_to="schoolImages/")
    email_id   = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
