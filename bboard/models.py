from datetime import datetime
from os.path import splitext

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.core import validators
from django.core.exceptions import ValidationError
from django.db import models


def get_timestamp_path(instance, filename):
    return f'{datetime.now().timestamp(), splitext(filename)[1]}'


class RubricQuerySet(models.QuerySet):
    def order_by_bb_count(self):
        return super().annotate(
            cnt=models.Count('bb')).order_by('-cnt')


class RubricManager(models.Manager):
    # def get_queryset(self):
    #     return super().get_queryset().order_by('order', 'name')
    #
    # def order_by_bb_count(self):
    #     return super().get_queryset().annotate(
    #         cnt=models.Count('bb')).order_by('-cnt')
    def get_queryset(self):
        return RubricQuerySet(self.model, using=self._db)

    def order_by_bb_count(self):
        return self.get_queryset().order_by_bb_count()


class BbManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().order_by('price')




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

    order = models.SmallIntegerField(
        default=0,
        db_index=True,
    )

    objects = models.Manager()
    bbs = RubricManager()

    # objects = RubricQuerySet.as_manager()
    # objects = models.Manager.from_queryset(RubricQuerySet)()


    class Meta:
        verbose_name = 'Рубрика'
        verbose_name_plural = 'Рубрики'
        ordering = ('order', 'name')

    def __str__(self):
        return self.name


class RefRubric(Rubric):
    class Meta:
        proxy = True
        ordering = ['-name']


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
        # validators=[
        #     validators.RegexValidator(regex='^,{4,}$'),
        # ],
        # error_messages ={'invalid': 'Гони 4 символа хотя бы'},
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
        # validators=[validate_even],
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

    objects = models.Manager()
    by_price = BbManager()

    # archive = models.FileField(upload_to=get_timestamp_path)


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



"""Начало тут"""

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Поле имейла пустое')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_superuser', True)

        return self.create_user(email, password, **extra_fields)


#
# class EmailUser(AbstractBaseUser, PermissionsMixin):
#     email = models.EmailField(unique=True, verbose_name='Имейл')
#     name = models.CharField(max_length=50, verbose_name='Имя')
#     surname = models.CharField(max_length=50, verbose_name='Фамилия')
#     created = models.DateTimeField(auto_now_add=True)
#
#     objects = CustomUserManager()
#
#     USERNAME_FIELD = 'email'
#
#     def __str__(self):
#         return self.email
