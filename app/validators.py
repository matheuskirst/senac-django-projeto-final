from datetime import date

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

def validate_date_of_birth(date_of_birth: date):
    today = date.today()

    min_age = 18

    limit_date = date(day=today.day, month=today.month, year=today.year - min_age)

    if date_of_birth > today:
        raise ValidationError(
            _("A data de nascimento não pode ser depois da data atual."),
            params={"date_of_birth": date_of_birth}
        )

    if date_of_birth > limit_date:
        raise ValidationError(
            _(f"A idade mínima é de {min_age} anos."),
            params={"date_of_birth": date_of_birth}
        )

def validate_cpf(cpf: str):
    if not cpf.isnumeric():
        raise ValidationError(
            _("O cpf deve ser composto inteiramente por números."),
            params={"cpf": cpf}
        )
