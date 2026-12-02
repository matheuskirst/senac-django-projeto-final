from django.conf import settings
from django.db import models
from django.core.validators import MinLengthValidator

from ..validators import validate_date_of_birth, validate_cpf

class EmployeeProfile(models.Model):
    first_name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ]
    )
    last_name = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ]
    )
    cpf = models.CharField(
        max_length=11,
        validators=[
            MinLengthValidator(11, "O campo deve conter 11 caracteres."),
            validate_cpf,
        ],
        unique=True,
        error_messages={'unique': 'Este CPF já está cadastrado.'}
    )
    date_of_birth = models.DateField(
        validators=[validate_date_of_birth]
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="employee_profile")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
