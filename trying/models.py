from django.db import models

class Kiosk(models.Model):

    name = models.CharField(
        max_length=40,
        verbose_name='Название киоска'
    )

    location = models.CharField(
        max_length=50,
        verbose_name='Местоположение киоска'
    )

    def __str__(self):
        return f'Киоск: {self.name}'

    class Meta:
        verbose_name = 'Киоск',
        verbose_name_plural = 'Киоски',
        ordering = ['-published']

    kiosk = models.ManyToManyField('IceCream')


class IceCream(models.Model):

    name = models.CharField(
        max_length=35,
        verbose_name='Название мороженого'
    )

    price = models.IntegerField(
        max_length=15,
        verbose_name='Цена',
    )

    ice_cream = models.ManyToManyField('Kiosk')

    def __str__(self):
        return f'Мороженое: {self.name}'

    class Meta:
        verbose_name = 'Мороженое',
        verbose_name_plural = 'Мороженое',
        ordering = ['-published']



class Human(models.Model):

    name = models.CharField(
        max_length=40,
        verbose_name='Имя человека',
    )

    vallet_size = models.DecimalField(
        max_digits=18,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Размер кошелька',
    )

    def __str__(self):
        return f'Человек: {self.name}'

    class Meta:
        verbose_name = 'Человек',
        verbose_name_plural = 'Люди',
        ordering = ['-published']


class Child(models.Model):

    name = models.CharField(
        max_length=40,
        verbose_name='Имя Ребёнка'
    )

    vallet_size = models.IntegerField(
        max_length=4,
        null=False,
        blank=False,
        verbose_name='Возраст',
    )

    def __str__(self):
        return f'Ребёнок: {self.name}'

    class Meta:
        verbose_name = 'Ребёнок',
        verbose_name_plural = 'Дети',
        ordering = ['-published']
