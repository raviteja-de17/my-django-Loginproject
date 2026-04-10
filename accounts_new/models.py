from django.db import models

class UserProfile(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField()
    date_joined = models.DateTimeField(auto_now_add=True)
    # ✅ No password field at all

    def __str__(self):
        return self.username