from django.db import models

class Telefon(models.Model):
    modeli = models.CharField(max_length=120)
    xotirasi = models.CharField(max_length=1000)
    rangi = models.CharField(max_length=50)
    narxi = models.DecimalField(max_digits=12, decimal_places=0)
    reytingi = models.FloatField(default=0.0)
    rasm = models.ImageField(upload_to='telefons/')
    tavsif = models.TextField()

    def __str__(self):
        return self.modeli

