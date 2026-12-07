# Generated manually for backend-driven deal cards

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('deals', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='deal',
            name='description',
            field=models.TextField(blank=True, verbose_name='Описание'),
        ),
        migrations.AddField(
            model_name='deal',
            name='is_featured',
            field=models.BooleanField(default=True, verbose_name='Показывать на главной'),
        ),
        migrations.AlterModelOptions(
            name='deal',
            options={'ordering': ['id'], 'verbose_name': 'Сделка', 'verbose_name_plural': 'Сделки'},
        ),
        migrations.AlterField(
            model_name='deal',
            name='image',
            field=models.FileField(upload_to='deals', verbose_name='Фото'),
        ),
    ]
