from django.db import models

class MediaTypeManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset()

    def audio(self):
        return self.get_queryset().filter(type='Audio')

    def video(self):
        return self.get_queryset().filter(type='Video')

    def image(self):
        return self.get_queryset().filter(type='Image')


class Media(models.Model):
    name = models.CharField(max_length=50)
    type = models.CharField(max_length=20)
    format = models.CharField(max_length=10)
    size = models.IntegerField()   # Size in MB
    duration_secs = models.IntegerField(default=0)

    objects = models.Manager()          # default manager
    media = MediaTypeManager()          # custom manager

    def duration_mins(self):
        return self.duration_secs // 60

    def __str__(self):
        return self.name
