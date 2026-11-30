from django.db import models
from django.core.validators import MinLengthValidator

from .employee_profile import EmployeeProfile

class Warehouse(models.Model):
    name = models.CharField(
        max_length=50,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ],
    )
    address = models.CharField(
        max_length=50,
        validators=[
            MinLengthValidator(1, "O campo deve conter pelo menos 1 caractere."),
        ],
    )

    manager = models.ForeignKey(EmployeeProfile, null=True, on_delete=models.SET_NULL)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
