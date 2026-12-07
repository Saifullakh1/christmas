from django.conf import settings
from django.core.files import File
from django.db import migrations, models


ORIGINAL_DEALS = (
    ('Deal One', 'd1.png'),
    ('Deal Two', 'd2.png'),
    ('Deal Three', 'd3.png'),
    ('Deal Four', 'd4.png'),
)


def add_original_deals(apps, schema_editor):
    Deal = apps.get_model('deals', 'Deal')
    deals = Deal.objects.using(schema_editor.connection.alias)
    storage = Deal._meta.get_field('image').storage
    source_directory = settings.BASE_DIR / 'static' / 'images'

    for position, (title, filename) in enumerate(ORIGINAL_DEALS, start=1):
        image_name = f'deals/original/{filename}'
        if not storage.exists(image_name):
            with (source_directory / filename).open('rb') as source:
                image_name = storage.save(image_name, File(source))
        deals.get_or_create(position=position, defaults={'title': title, 'image': image_name})


def remove_original_deals(apps, schema_editor):
    Deal = apps.get_model('deals', 'Deal')
    Deal.objects.using(schema_editor.connection.alias).filter(
        position__range=(1, len(ORIGINAL_DEALS)),
    ).delete()


class Migration(migrations.Migration):
    dependencies = [('deals', '0001_initial')]

    operations = [
        migrations.AddField(
            model_name='deal',
            name='position',
            field=models.PositiveSmallIntegerField(default=5, editable=False),
        ),
        migrations.AlterModelOptions(
            name='deal',
            options={
                'ordering': ('position', 'pk'),
                'verbose_name': 'Сделка',
                'verbose_name_plural': 'Сделки',
            },
        ),
        migrations.RunPython(add_original_deals, remove_original_deals),
    ]
