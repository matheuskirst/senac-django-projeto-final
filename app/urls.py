from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .forms import AppAuthenticationForm
from .views import (
    Dashboard,

    CreateEmployeeView,
    EditEmployeeView,
    PersonnelView,

    CreateProductView,
    EditProductView,
    InventoryView,
    MovementHistoryView,
    SearchProductsView,

    CreateResupplyView,
    ResupplyOrdersView
)

urlpatterns = [
    path("login/", LoginView.as_view(
        template_name="login.html",
        authentication_form=AppAuthenticationForm,
        redirect_authenticated_user = True
    ), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

    path("", Dashboard.as_view(), name="dashboard"),

    path("personnel/register/", CreateEmployeeView.as_view(), name="create-employee"),
    path("personnel/<int:id>/", EditEmployeeView.as_view(), name="edit-employee"),
    path("personnel/", PersonnelView.as_view(), name="personnel"),

    path("inventory/register/", CreateProductView.as_view(), name="create-product"),
    path("inventory/<int:id>/", EditProductView.as_view(), name="edit-product"),
    path("inventory/", InventoryView.as_view(), name="inventory"),
    path("inventory/history/", MovementHistoryView.as_view(), name="inventory-history"),
    path("resupply/search", SearchProductsView.as_view(), name="search-products"),

    path("resupply/new", CreateResupplyView.as_view(), name="create-resupply"),
    path("resupply/", ResupplyOrdersView.as_view(), name="resupply"),
]
