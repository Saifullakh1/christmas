from django.db import models


class Deal(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    image = models.FileField(upload_to="deals", verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Сделка'
        verbose_name_plural = 'Сделки'
        # ordering = ['-id']

class Donate(models.Model):
    image = models.ImageField(upload_to="donate", verbose_name="Фото")

    def __str__(self):
        return self.image.name

    class Meta:
        verbose_name = 'Donate'
        verbose_name_plural = 'Donate'