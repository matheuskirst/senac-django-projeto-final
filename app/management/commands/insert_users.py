from django.core.management import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

from ...models import EmployeeProfile
from ...groups import ADMINISTRATOR_GROUP, MANAGER_GROUP, OPERATOR_GROUP

class Command(BaseCommand):
    help = "Populate the database with employees"

    def handle(self, *args, **options):
        self.create_admin()
        self.create_manager()
        self.create_operator()

    def create_admin(self):
        User = get_user_model()

        user = User.objects.create_user(
            username='administrador',
            password='Teste12345',
            is_employee=True
        )

        user.groups.add(Group.objects.get(name=ADMINISTRATOR_GROUP))

        EmployeeProfile.objects.create(
            first_name="John",
            last_name="Admin",
            cpf="12345678901",
            date_of_birth="2000-01-02",
            user=user
        )

    def create_manager(self):
        User = get_user_model()

        user = User.objects.create_user(
            username='gerente',
            password='Teste12345',
            is_employee=True
        )

        user.groups.add(Group.objects.get(name=MANAGER_GROUP))

        EmployeeProfile.objects.create(
            first_name="Roberto",
            last_name="Wilger",
            cpf="32145666512",
            date_of_birth="2000-01-02",
            user=user
        )

    def create_operator(self):
        User = get_user_model()
        
        user = User.objects.create_user(
            username='operador',
            password='Teste12345',
            is_employee=True
        )

        user.groups.add(Group.objects.get(name=OPERATOR_GROUP))

        EmployeeProfile.objects.create(
            first_name="Cristiana",
            last_name="Marston",
            cpf="32145666590",
            date_of_birth="2000-01-02",
            user=user
        )
