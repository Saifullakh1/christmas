from django.db import models

class DealsSection(models.Model):
    title = models.CharField("Заголовок секции", max_length=200, default="Лучшие предложения")
    description = models.TextField("Описание секции", blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Секция предложений"
        verbose_name_plural = "Секция предложений"


class Deal(models.Model):
    title = models.CharField("Тайтл карточки", max_length=200)
    description = models.TextField("Описание", blank=True)
    image = models.ImageField("Картинка", upload_to="deals/", blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Предложение"
        verbose_name_plural = "Предложения"
