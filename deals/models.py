from django.db import models
from django.utils.text import Truncator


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


class HeroSlide(models.Model):
    image = models.ImageField(upload_to="hero", verbose_name="Фото")
    title = models.CharField(max_length=120, blank=True, verbose_name="Заголовок")
    subtitle = models.CharField(max_length=200, blank=True, verbose_name="Подзаголовок")

    def __str__(self):
        return str(self.image)

    class Meta:
        verbose_name = "Слайд главного блока"
        verbose_name_plural = "Слайды главного блока"
        ordering = ["pk"]


class DonationPhoto(models.Model):
    image = models.ImageField(upload_to="donations", verbose_name="Фото")
    caption = models.CharField(max_length=200, blank=True, verbose_name="Подпись")

    def __str__(self):
        return str(self.image)

    class Meta:
        verbose_name = "Фото раздела Donate"
        verbose_name_plural = "Фото раздела Donate"
        ordering = ["pk"]


class Wish(models.Model):
    author = models.CharField(max_length=120, blank=True, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст пожелания")

    def __str__(self):
        return Truncator(self.text).chars(60)

    class Meta:
        verbose_name = "Пожелание"
        verbose_name_plural = "Пожелания"
        ordering = ["pk"]
