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
    image = models.FileField(upload_to="deals", verbose_name="Фото")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    def __str__(self):
        return self.title
    class Meta:
        verbose_name = 'Сотрудники'
        verbose_name_plural = 'Сотруддники'

    
class Donate(models.Model):
    title = models.CharField(max_length=255)
    image = models.FileField(upload_to='donate/')
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Пожертвование'
        verbose_name_plural = 'Пожертвования'
    