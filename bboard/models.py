from django.core import validators
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import PROTECT


def validate_even(val):
    if val % 2 != 0:
        raise ValidationError('Число %(value)s нечётное', code='odd',
                              params={'value': val})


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
    # KINDS = (
    #     ('b', 'Куплю'),
    #     ('s', 'Продам'),
    #     ('c', 'Обменяю'),
    # )
    #
    KINDS = (
        ('Купля-продажа', (
            ('b', 'Куплю'),
            ('s', 'Продам'),
        )),
        ('Обмен', (
            ('c', 'Обменяю'),
        )),
    )

    # KINDS = (
    #     (None, 'Ввыберите тип публикуемого объявления'),
    #     ('b', 'Куплю'),
    #     ('s', 'Продам'),
    #     ('c', 'Обменяю'),
    # )

    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
        verbose_name='Тип объявления',
    )


    title = models.CharField(
        max_length=50,
        verbose_name='Товар',
        validators=[
            validators.RegexValidator(regex='^,{4,}$'),
        ],
        error_messages ={'invalid': 'Гони 4 символа хотя бы'},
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
        validators=[validate_even],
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

    # def save(self, *args, **kwargs):
    #     if self.is_model_correct():
    #     super().save(*args, **kwargs)

    # def delete(self, *args, **kwargs):
    #     if self.need_to_delete():
    #         super().delete(*args, **kwargs)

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




class Location(models.Model):
    address = models.CharField(max_length=130, verbose_name='Адрес')
    opens = models.TimeField(verbose_name='Открытие', blank=True, null=True)
    closes = models.TimeField(verbose_name='Закрытие', blank=True, null=True)

    class Meta:
        verbose_name = 'Локация',
        verbose_name_plural = 'Локации',

    def __str__(self):
        return self.address


class IceCream(models.Model):
    flavour = models.CharField(max_length=80, verbose_name='Вкус')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    price = models.PositiveIntegerField(max_length=12, verbose_name='Цена')
    location = models.ForeignKey(Location, on_delete=PROTECT, verbose_name='Локация')
    not_for_mortal_eyes = models.CharField(max_length= 80,
                                           verbose_name='Поля которые не показываются на сайте')

    class Meta:
        verbose_name = 'Мороженое',
        verbose_name_plural = 'Мороженое',

    def __str__(self):
        return self.flavour
