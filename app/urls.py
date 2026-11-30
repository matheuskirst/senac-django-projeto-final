from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from . import views
from .forms import AppAuthenticationForm
from .new_views import RegisterEmployee, RegisterProduct, RegisterSupplier, RegisterWarehouse, Personnel, EditEmployee, Warehouses

urlpatterns = [
    path("login/", LoginView.as_view(
        template_name="login.html",
        authentication_form=AppAuthenticationForm,
        redirect_authenticated_user = True
    ), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    path("", views.dashboard, name="dashboard"),

    path("personnel/", Personnel.as_view(), name="personnel"),
    path("personnel/register/", RegisterEmployee.as_view(), name="register-employee"),
    path("personnel/<int:id>/", EditEmployee.as_view(), name="edit-employee"),

    path("warehouses/", Warehouses.as_view(), name="warehouses"),
    path("warehouses/register/", RegisterWarehouse.as_view(), name="register-warehouse"),
    # path("warehouses/product/register/", .as_view(), name="add-stock"),
    path("warehouses/<int:id>/", views.warehouse, name="warehouse"),
    path("warehouses/<int:id>/inventory/", views.inventory, name="inventory"),

    path("product/register/", RegisterProduct.as_view(), name="register-product"),

    path("suppliers/register/", RegisterSupplier.as_view(), name="register-supplier"),

    path("check-order/", views.check_order, name="check-order"),
]
