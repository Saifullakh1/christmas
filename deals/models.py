
from django.db import models


# 1. Best Deals
class Deal(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Название"
    )
    subtitle = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Подзаголовок"
    )
    image = models.ImageField(
        upload_to="deals/",
        verbose_name="Фотография"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


# 2. Donate
class Donate(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Название"
    )
    image = models.ImageField(
        upload_to="donate/",
        verbose_name="Фотография"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Пожертвование"
        verbose_name_plural = "Пожертвования"


# 3. Slides
class Slides(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Название"
    )
    image = models.ImageField(
        upload_to="slides/",
        verbose_name="Фотография"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Слайд"
        verbose_name_plural = "Слайды"


# 4. Testimonials
class Testimonial(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Имя"
    )
    image = models.ImageField(
    upload_to="testimonials/",
    blank=True,
    null=True,
    verbose_name="Фотография"
)
    description = models.TextField(
        blank=True,
        verbose_name="Отзыв"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"


# 5. Contact Messages
class ContactMessage(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="Имя"
    )
    email = models.EmailField(
        verbose_name="Email"
    )
    phone = models.CharField(
        max_length=30,
        verbose_name="Номер телефона"
    )
    message = models.TextField(
        verbose_name="Сообщение"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата отправки"
    )

    def __str__(self):
        return f"{self.name} — {self.email}"

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        ordering = ["-created_at"]


# 6. Subscribers
class Subscriber(models.Model):
    email = models.EmailField(
        unique=True,
        verbose_name="Email"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата подписки"
    )

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Подписчик"
        verbose_name_plural = "Подписчики"
        ordering = ["-created_at"]