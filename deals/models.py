from django.db import models


class Deal(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    image = models.FileField(upload_to="deals", verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")
    deal_name = models.CharField(max_length=200, blank=True, verbose_name="Название сделки")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Сделка'
        verbose_name_plural = 'Сделки'
