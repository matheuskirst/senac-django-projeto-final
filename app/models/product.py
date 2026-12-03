from django.db import models
from django.core.validators import MinLengthValidator, ProhibitNullCharactersValidator

from .product_category import ProductCategory

class Product(models.Model):
    name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(1, message="O campo deve conter pelo menos 1 caractere."),
            ProhibitNullCharactersValidator(message="Caracteres nulos não são permitidos.")
        ],
    )
    description = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ],
        null=True,
        blank=True
    )

    category = models.ForeignKey(ProductCategory, null=True, on_delete=models.SET_NULL)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
