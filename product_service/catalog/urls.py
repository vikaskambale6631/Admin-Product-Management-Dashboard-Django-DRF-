from .views import admin_panel, api_directory, api_frontend_page, api_tester
from .views import category_page
from .views import CategoryListView
from .views import product_create_page
from django.urls import path
from .views import (
    ProductCreateView,
    ProductListView,
    ProductUpdateView,
    ProductDeleteView,
    ProductSearchView,
    ProductFilterByCategoryView,
    CategoryWithProductsView
)

urlpatterns = [
    path('products/create/', ProductCreateView.as_view()),
    path('products/', ProductListView.as_view()),
    path('products/update/<int:pk>/', ProductUpdateView.as_view()),
    path('products/delete/<int:pk>/', ProductDeleteView.as_view()),
    path('products/search/', ProductSearchView.as_view()),
    path('products/category/<int:category_id>/', ProductFilterByCategoryView.as_view()),
    path('categories/products/', CategoryWithProductsView.as_view()),
    path('categories/', CategoryListView.as_view()),
    path('categories-page/', category_page, name='categories-page'),
    path('catalog-ui/', api_frontend_page, name='catalog-ui'),
    path('product-create/', product_create_page, name='product-create'),
    path('admin-panel/', admin_panel, name='admin-panel'),
    path('api-tester/', api_tester, name='api-tester'),
    path("directory/", api_directory, name="api-directory"),
    






   

]
