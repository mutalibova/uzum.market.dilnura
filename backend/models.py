from django.db import models


class Narsalar(models.Model):
    img = models.ImageField(upload_to='media/')
    original = models.BooleanField()
    asl_narhi = models.IntegerField()
    skid_narhi = models.IntegerField(blank=True, null=True)
    tavsifi = models.TextField()
    sharhlar = models.CharField(max_length=500)

    def __str__(self):
        return self.tavsifi
     