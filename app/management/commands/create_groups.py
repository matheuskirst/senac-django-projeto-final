from django.core.management import BaseCommand
from django.contrib.auth.models import Group, Permission

from app.groups import ADMINISTRATOR_GROUP, MANAGER_GROUP, OPERATOR_GROUP

class Command(BaseCommand):
    help = "Create app groups"

    def handle(self, *args, **options):
        try:
            Group.objects.get_or_create(name=ADMINISTRATOR_GROUP)
            Group.objects.get_or_create(name=MANAGER_GROUP)
            Group.objects.get_or_create(name=OPERATOR_GROUP)
            self.add_admin_permissions()
            self.add_manager_permissions()
            self.add_operator_permissions()
        except Exception as e:
            print(f'Database error: {e}')

    def add_admin_permissions(self):
        try:
            group = Group.objects.get(name=ADMINISTRATOR_GROUP)
            employee_perm = ['view_employeeprofile', 'add_employeeprofile', 'change_employeeprofile', 'delete_employeeprofile']
            product_perm = ['add_product', 'view_product', 'change_product', 'delete_product']
            stock_perm = ['view_inventoryrecord', 'add_inventoryrecord', 'change_inventoryrecord', 'delete_inventoryrecord']
            orders_perm = ['add_resupplyorder', 'view_resupplyorder', 'change_resupplyorder', 'delete_resupplyorder']
            ordersitem_perm = ['add_resupplyorderitem', 'view_resupplyorderitem', 'change_resupplyorderitem', 'delete_resupplyorderitem']

            codenames = employee_perm + product_perm + stock_perm + orders_perm + ordersitem_perm

            permissions = Permission.objects.filter(content_type__app_label='app', codename__in=codenames)
            for permission in permissions.all():
                group.permissions.add(permission)
        except Exception as e:
            print(f'Database error: {e}')

    def add_manager_permissions(self):
        try:
            group = Group.objects.get(name=MANAGER_GROUP)
            product_perm = ['add_product', 'view_product', 'change_product', 'delete_product']
            stock_perm = ['view_inventoryrecord', 'add_inventoryrecord', 'change_inventoryrecord', 'delete_inventoryrecord']
            orders_perm = ['add_resupplyorder', 'view_resupplyorder', 'change_resupplyorder', 'delete_resupplyorder']
            ordersitem_perm = ['add_resupplyorderitem', 'view_resupplyorderitem', 'change_resupplyorderitem', 'delete_resupplyorderitem']

            codenames = product_perm + stock_perm + orders_perm + ordersitem_perm

            permissions = Permission.objects.filter(content_type__app_label='app', codename__in=codenames)
            for permission in permissions.all():
                group.permissions.add(permission)
        except Exception as e:
            print(f'Database error: {e}')

    def add_operator_permissions(self):
        try:
            group = Group.objects.get(name=OPERATOR_GROUP)
            product_perm = ['view_product']
            stock_perm = ['view_inventoryrecord']
            orders_perm = ['view_resupplyorder']
            ordersitem_perm = ['view_resupplyorderitem']

            codenames = product_perm + stock_perm + orders_perm + ordersitem_perm

            permissions = Permission.objects.filter(content_type__app_label='app', codename__in=codenames)
            for permission in permissions.all():
                group.permissions.add(permission)
        except Exception as e:
            print(f'Database error: {e}')
