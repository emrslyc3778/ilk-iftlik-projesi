from django.db import models
from django.contrib.auth.models import User

class Ekipman(models.Model):
    isim=models.CharField(max_length=50)
    aciklama=models.TextField()
    fiyat=models.DecimalField(max_digits=10,
                              decimal_places=2)
    resim=models.ImageField( upload_to="ekipmanlar/",null=True, blank=True)

def __str__(self):
    return self.ad

