from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .forms import AppAuthenticationForm
from .views import (
    EditEmployee,
    EditProduct,
    EditStock,
    Dashboard,
    ListInventoryHistory,
    ListInventory,
    ListPersonnel,
    ListProduct,
    NewResupplyOrder,
    RegisterEmployee,
    RegisterProduct,
    RegisterSupplier,
)

urlpatterns = [
    path("login/", LoginView.as_view(
        template_name="login.html",
        authentication_form=AppAuthenticationForm,
        redirect_authenticated_user = True
    ), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    path("", Dashboard.as_view(), name="dashboard"),

    path("personnel/", ListPersonnel.as_view(), name="personnel"),
    path("personnel/register/", RegisterEmployee.as_view(), name="register-employee"),
    path("personnel/<int:id>/", EditEmployee.as_view(), name="edit-employee"),
    
    path("suppliers/register/", RegisterSupplier.as_view(), name="register-supplier"),

    path("products/", ListProduct.as_view(), name="products"),
    path("products/register/", RegisterProduct.as_view(), name="register-product"),
    path("products/<int:id>/", EditProduct.as_view(), name="edit-product"),

    path("inventory/", ListInventory.as_view(), name="inventory"),
    path("inventory/register/", RegisterProduct.as_view(), name="register-product"),
    path("inventory/<int:id>/", EditStock.as_view(), name="edit-stock"),
    path("inventory/history/", ListInventoryHistory.as_view(), name="inventory-history"),

    # path("orders/resupply", "", name="resupply-orders"),
    path("orders/resupply/new", NewResupplyOrder.as_view(), name="request-resupply"),

    # path("shipments", "", name="shipments"),
    # path("shipment/checkin", "", name="check-shipment"),
]
