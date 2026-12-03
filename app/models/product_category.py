from django.db import models
from django.core.validators import MinLengthValidator

class ProductCategory(models.Model):
    name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ],
        unique=True
    )

    sku_code = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
