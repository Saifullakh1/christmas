from django.conf import settings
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
    image = models.FileField(upload_to="deals", verbose_name="Фото")
    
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
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'

    
class Donate(models.Model):
    title = models.CharField(max_length=255)
    image = models.FileField(upload_to='donate/')
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Пожертвование'
        verbose_name_plural = 'Пожертвования'


class Subscribe(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Подписка'
        verbose_name_plural = 'Подписки'


class Notification(models.Model):
    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications'
    )
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at', '-pk']
        indexes = [models.Index(fields=['recipient', 'is_read'])]
        verbose_name = 'Уведомление'
        verbose_name_plural = 'Уведомления'
