from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .forms import AppAuthenticationForm
from .views import (
    Dashboard,
    RegisterEmployee,
    EditEmployee,
    RegisterProduct,
    RegisterSupplier,
    PersonnelList,
    InventoryList,
)

urlpatterns = [
    path("login/", LoginView.as_view(
        template_name="login.html",
        authentication_form=AppAuthenticationForm,
        redirect_authenticated_user = True
    ), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    path("", Dashboard.as_view(), name="dashboard"),

    path("personnel/", PersonnelList.as_view(), name="personnel"),
    path("personnel/register/", RegisterEmployee.as_view(), name="register-employee"),
    path("personnel/<int:id>/", EditEmployee.as_view(), name="edit-employee"),

    path("inventory/", InventoryList.as_view(), name="inventory"),
    path("inventory/register/", RegisterProduct.as_view(), name="register-product"),

    path("suppliers/register/", RegisterSupplier.as_view(), name="register-supplier"),
]
