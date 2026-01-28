from django.core import validators
from django.core.exceptions import ValidationError
from django.db import models




class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name='Название'
    )

    class Meta:
        verbose_name = 'Рубрика'
        verbose_name_plural = 'Рубрики'
        ordering = ('name', )

    def __str__(self):
        return self.name


class Bb(models.Model): #Таблица в базе данных (модель)

    KINDS = (
        ('Купля-продажа', (
            ('b', 'Куплю'),
            ('s', 'Продам'),
        )),
        ('Обмен', (
            ('c', 'Обменяю'),
        )),
    )


    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
        verbose_name='Тип объявления',
    )


    title = models.CharField(
        max_length=50,
        verbose_name='Товар',
    )

    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание',
    )

    price = models.DecimalField(
        max_digits=13,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Цена',
    )

    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано',
    )

    rubric = models.ForeignKey(
        'Rubric',
        null=True,
        on_delete=models.PROTECT,
        verbose_name='Рубрика',
    )

    def __str__(self):
        return f'Объявление: {self.title}'

    def title_and_price(self):
        if self.price:
            return f'{self.title} ({self.price})'
        else:
            return self.title

    title_and_price.short_description = 'Название и цена'

    def clean(self):
        errors = {}
        if not self.content:
            errors['content'] = ValidationError('Укажите описание товара')

        if self.price and self.price < 0:
            errors['price'] = ValidationError('Цена не может быть отрицательной')

        if errors:
            raise ValidationError(errors)


    class Meta:
        verbose_name = 'Объявление',
        verbose_name_plural = 'Объявления',
        ordering = ['-published']


class Weather(models.Model): #Таблица в базе данных (модель)

    QUARTERS = (
        ('Хорошие', (
            ('p', 'Весна'),
            ('a', 'Осень'),
            ('s', 'Лето'),
        )),
        ('Плохие', (
            ('w', 'Зима'),
        )),
    )

    kind = models.CharField(
        max_length=1,
        choices=QUARTERS,
        default='W',
        verbose_name='Сезон года',
    )


    name = models.CharField(
        max_length=50,
        verbose_name='Название',
    )

    description = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание',
    )

    funny_numbers = models.DecimalField(
        max_digits=13,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Забавные циферки',
    )

    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано',
    )

    def __str__(self):
        return f'Погода: {self.name}'

    class Meta:
        verbose_name = 'Погода',
        verbose_name_plural = 'Погода'
