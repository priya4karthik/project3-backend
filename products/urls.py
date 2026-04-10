# products/urls.py
from django.urls import path
from .views import ProductSearchView, CategoryListView

urlpatterns = [
    path("search/",     ProductSearchView.as_view(), name="product-search"),
    path("categories/", CategoryListView.as_view(),  name="category-list"),
]
