from datetime import datetime
from os.path import splitext

from django.core.exceptions import ValidationError
from decimal import Decimal
from django.db import models
from django.db.models import Sum
from django.core import validators



def get_timestamp_path(instance, filename):
    return f'{datetime.now().timestamp()}{splitext(filename)[1]}'



def get_min_length():
    min_length = 4
    return min_length

def validate_even(val):
    if val % 2 != 0:
        raise ValidationError('Number %(value) is uneven',
                              code='odd',
                              params={'value': val}
        )

# Валидатор для отрицательных чисел в поле "цена"
def validate_if_negative(value):
    if value < Decimal('0'):
        raise ValidationError(
            'Price cannot be negative (your price: %(value)s)',
            params={'value': value},
        )

class MinMaxValueValidator:
    def __init__(self, min_value, max_value):
        self.min_value = min_value
        self.max_value = max_value

    def __call__(self, val):
        if val < self.min_value or val > self.max_value:
            raise ValidationError(
                'Number must be in range from'
                '%(min) to %(max)',
                code='out_of_range',
                params={'min': self.min_value, 'max': self.max_value},
            )

class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name='Название',
    )

    def __str__(self):
        return f'{self.name}'

    #метод для вывода суммы товаров
    def total_price(self):
        return self.bb_set.aggregate(
            total=Sum('price')
        )['total'] or Decimal('0')

    class Meta:
        verbose_name='Рубрика',
        verbose_name_plural='Рубрики',
        ordering=('name',)

class Bb(models.Model):
    KINDS=(
        (None, 'Выберите тип публикуемого обьявления'),
        ('b', 'Куплю'),
        ('s', 'Продам'),
        ('c', 'Обменяю'),
    )

    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
        verbose_name='Тип обьявления',
    )

    title = models.CharField(
        max_length=50,
        verbose_name='Item',
        validators=[validators.RegexValidator(regex=r'^.{4,}$',),
        ],
        error_messages={'invalid': 'Items name must be 4 symbols or more'}
    )
    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='Description',
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Price',
        validators=[validate_even, validate_if_negative],

    )
    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Published',
    )

    rubric = models.ForeignKey(
        'Rubric',
        null=False,
        blank=False,
        on_delete=models.PROTECT,
        verbose_name='Рубрика',
        default=1
    )

    # archive = models.FileField(upload_to=get_timestamp_path)

    def __str__(self):
        return self.title

    #метод для вывода id и названия товара
    def id_and_title(self):
        return f'{self.id}: {self.title}'

    id_and_title.short_description = 'ID и название'

    def title_and_price(self):
        return f'{self.title} — {self.price}'

    title_and_price.short_description = 'Название и цена'

    def id_and_price(self):
        return f'{self.id} — {self.price}'

    id_and_price.short_description = 'ID и цена'

    def clean(self):
        errors = {}
        if not self.content:
            errors['content'] = ValidationError(
                'Fill the Content field!'
            )

        if self.price and self.price < 0:
            errors['price'] = ValidationError(
                'Price cannot be negative!'
            )

        if errors:
            return ValidationError(errors)

    class Meta:
        verbose_name = 'Announcement'
        verbose_name_plural = 'Announcements'
        ordering = ('-published',)


class Img(models.Model):
    img = models.ImageField(
        verbose_name='Изображение',
        upload_to=get_timestamp_path,
    )

    desc = models.TextField(verbose_name='Описание')

    class Meta:
        verbose_name = 'Изображение'
        verbose_name_plural = 'Изображения'