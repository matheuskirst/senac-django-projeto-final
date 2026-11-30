from django.db import models
from django.core.validators import MinLengthValidator

class Supplier(models.Model):
    company_name = models.CharField(
        max_length=50,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ],
    )
    contact_name = models.CharField(
        max_length=50,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ],
    )
    email = models.CharField(
        max_length=320,
        validators=[
            MinLengthValidator(3, "O campo deve conter pelo menos 3 caracteres."),
        ],
    )
    phone_number = models.CharField(
        max_length=20,
        validators=[
            MinLengthValidator(7, "O campo deve conter pelo menos 7 caracteres."),
        ],
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
