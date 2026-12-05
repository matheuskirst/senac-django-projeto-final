from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .forms import AppAuthenticationForm
from .views import (
    EditEmployee,
    EditProduct,
    Dashboard,
    ListHistory,
    ListInventory,
    ListPersonnel,
    RegisterEmployee,
    RegisterProduct,
    ResupplyOrders,
    CreateResupply,
    SearchProducts,
    ResupplyCheckinOrder,
    ResupplyCheckin,
    ValidateResupplyItem,
    DeleteEmployee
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
    path("personnel/delete/<int:id>/", DeleteEmployee.as_view(), name="delete-employee"),
    path("personnel/<int:id>/", EditEmployee.as_view(), name="edit-employee"),

    path("inventory/register/", RegisterProduct.as_view(), name="register-product"),
    path("inventory/", ListInventory.as_view(), name="inventory"),
    path("inventory/<int:id>/", EditProduct.as_view(), name="edit-product"),
    path("inventory/history/", ListHistory.as_view(), name="inventory-history"),

    path("resupply/", ResupplyOrders.as_view(), name="resupply"),
    path("resupply/<int:id>", ResupplyOrders.as_view(), name="view-resupply"),
    path("resupply/new", CreateResupply.as_view(), name="create-resupply"),
    path("resupply/search", SearchProducts.as_view(), name="search-products"),
    path("resupply/checkin", ResupplyCheckin.as_view(), name="resupply-checkin"),
    path("resupply/checkin/<int:order_id>", ResupplyCheckinOrder.as_view(), name="resupply-checkin-order"),
    path("resupply/checkin/<int:order_id>/validate/<int:item_id>", ValidateResupplyItem.as_view(), name="validate-resupply-item"),
]
