from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField('Название', max_length=200)
    slug = models.SlugField('URL-имя', max_length=200, unique=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='Родительская категория'
    )
    image = models.ImageField('Изображение', upload_to='categories/', blank=True, null=True)
    description = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        # Для простоты будем строить URL только по slug, но потом можно учесть иерархию
        return reverse('products:category_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    class UnitChoices(models.TextChoices):
        PIECES = 'pcs', 'шт.'
        KG = 'kg', 'кг'
        SQUARE_METER = 'm2', 'м²'
        LINEAR_METER = 'lm', 'пог.м'
        PACK = 'pack', 'упаковка'
        LITER = 'l', 'л'

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name='Категория'
    )
    article = models.CharField('Артикул', max_length=50, unique=True)
    name = models.CharField('Название', max_length=250)
    slug = models.SlugField('URL', max_length=250, unique=True)
    description = models.TextField('Описание', blank=True)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    unit = models.CharField(
        'Единица измерения',
        max_length=10,
        choices=UnitChoices.choices,
        default=UnitChoices.PIECES
    )
    stock = models.DecimalField(
        'Остаток на складе',
        max_digits=10,
        decimal_places=2,
        default=0,
        help_text='В выбранных единицах измерения (может быть дробным)'
    )
    is_available = models.BooleanField('В наличии', default=True)
    created_at = models.DateTimeField('Дата добавления', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.article} - {self.name}'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('products:product_detail', kwargs={'slug': self.slug})

class ProductImage(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='Товар'
    )
    image = models.ImageField('Изображение', upload_to='products/%Y/%m/%d/')
    is_main = models.BooleanField('Главное изображение', default=False)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Изображение товара'
        verbose_name_plural = 'Изображения товаров'
        ordering = ['-is_main', 'order']

    def __str__(self):
        return f'Изображение для {self.product.name}'