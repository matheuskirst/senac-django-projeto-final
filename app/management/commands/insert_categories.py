from django.core.management import BaseCommand

from ...models import ProductCategory

class Command(BaseCommand):
    help = "Populate the database with product categories"

    def handle(self, *args, **options):
        categories = (
            ("Eletrônicos"),
            ("Roupas"),
            ("Casa e Cozinha"),
            ("Alimentos e Bebidas"),
            ("Livros e Papelaria"),
            ("Saúde e Beleza"),
            ("Brinquedos e Jogos"),
            ("Joias e Acessórios"),
            ("Produtos para Pets"),
            ("Material de Escritório"),
            ("Outros"),
        )

        for name in categories:
            ProductCategory.objects.get_or_create(
                name=name
            )
