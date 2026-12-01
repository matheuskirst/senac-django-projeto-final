from datetime import date

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

def validate_date_of_birth(date_of_birth: date):
    today = date.today()

    max_age = 110

    limit_date = date(day=today.day, month=today.month, year=today.year - max_age)

    if date_of_birth > today:
        raise ValidationError(
            _("A data de nascimento não pode ser depois da data atual."),
            params={"date_of_birth": date_of_birth}
        )

    if date_of_birth < limit_date:
        raise ValidationError(
            _(f"A data limite mínima é de {max_age} anos atrás ({limit_date.strftime('%d/%m/%Y')})"),
            params={"date_of_birth": date_of_birth}
        )
