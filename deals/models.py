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
        
class Slides(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    image = models.FileField(upload_to="deals", verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    def __str__(self):
        return self.title
    class Meta:
        verbose_name = 'Слайд'
        verbose_name_plural = 'Слайды'
        
class Testimonial(models.Model):
    title = models.CharField(max_length=500, verbose_name="Название")
    image = models.FileField(upload_to="deals", blank=True, verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")
    email = models.EmailField(blank=True, verbose_name="Email")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Телефон")

    def __str__(self):
        return self.title
    class Meta:
        verbose_name = 'письмо'
        verbose_name_plural = 'письмо'

    
class Donate(models.Model):
    title = models.CharField(max_length=255)
    image = models.FileField(upload_to='donate/')
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Пожертвование'
        verbose_name_plural = 'Пожертвования'
    