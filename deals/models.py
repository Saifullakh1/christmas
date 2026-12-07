from django.db import models


class Deal(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.FileField(upload_to="deals")
    is_featured = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Сделка'
        verbose_name_plural = 'Сделки'
        ordering = ['id']
