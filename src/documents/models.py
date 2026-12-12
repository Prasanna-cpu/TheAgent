from django.db import models
from django.conf import settings
from django.utils import timezone


User = settings.AUTH_USER_MODEL



# Create your models here.
class Document(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title =  models.CharField(default="Title")
    content = models.TextField(blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    active_at = models.DateTimeField(auto_now_add=True, auto_now=False, blank=True, null=True)

    def __str__(self):
        return f"{self.title}"

    def save(self, *args, **kwargs):
        if self.active_at is None:
            self.active_at = timezone.now()
        super().save(*args, **kwargs)



