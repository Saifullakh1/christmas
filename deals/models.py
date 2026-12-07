from django.db import models


class Deal(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    image = models.FileField(upload_to="deals", verbose_name="Фото")
    text = models.TextField(blank=True, verbose_name="Описание")
    position = models.PositiveSmallIntegerField(default=5, editable=False)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ('position', 'pk')
        verbose_name = 'Сделка'
        verbose_name_plural = 'Сделки'
