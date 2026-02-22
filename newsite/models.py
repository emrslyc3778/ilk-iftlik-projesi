from django.db import models
from django.contrib.auth.models import User

class Ekipman(models.Model):
    isim=models.CharField(max_length=50)
    aciklama=models.TextField()
    fiyat=models.DecimalField(max_digits=10,decimal_places=2)

def __str__(self):
    return self.isim
class Ekipman_resim(models.Model):
    ekipman=models.ForeignKey(Ekipman,on_delete=models.CASCADE,related_name="resimler")
    resim=models.ImageField(upload_to="ekipmanlar/")
def __str__(self):
    return f"{self.ekipman.isim} - Resim"

