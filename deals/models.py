from django.db import models


class Deal(models.Model):
    title = models.CharField(max_length=255, verbose_name="Title")
    image = models.FileField(upload_to="deals", verbose_name="Photo")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Deal'
        verbose_name_plural = 'Deals'

class Wish(models.Model):
    author = models.CharField(max_length=255)
    wish = models.TextField()
    data_of_wish = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.author

    class Meta:
        verbose_name = 'Wish'
        verbose_name_plural = 'Wishs'