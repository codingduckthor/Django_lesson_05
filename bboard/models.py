from django.db import models

class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name='Название',
    )

    def __str__(self):
        return f'{self.name}'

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
    )
    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Published',
    )

    rubric = models.ForeignKey(
        'Rubric',
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        verbose_name='Рубрика',
    )

    def __str__(self):
        return self.title

    # def save(self, *args, **kwargs):
    #     if self.is_model_correct():
    #         super().save(*args, **kwargs)
    #
    # def delete(self, *args, **kwargs):
    #     if self.need_to_delete():
    #         super().delete(*args, **kwargs)

    def title_and_price(self):
        if self.price:
            return f'{self.title} ({self.price})'
        return f'{self.title}'

    title_and_price.short_description = 'Название и цена'

    class Meta:
        verbose_name = 'Announcement'
        verbose_name_plural = 'Announcements'
        ordering = ('-published',)
