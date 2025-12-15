from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Product, ProductCategory
from .serializers import ProductSerializer, ProductCategorySerializer

from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt



@method_decorator(csrf_exempt, name='dispatch')
class ProductCreateView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductUpdateView(generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductDeleteView(generics.DestroyAPIView):
    queryset = Product.objects.all()


class ProductSearchView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        name = self.request.query_params.get('name')
        return Product.objects.filter(name__icontains=name)


class ProductFilterByCategoryView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        category_id = self.kwargs['category_id']
        return Product.objects.filter(category_id=category_id)


class CategoryWithProductsView(generics.ListAPIView):
    queryset = ProductCategory.objects.prefetch_related('products')
    serializer_class = ProductCategorySerializer


class CategoryListView(generics.ListCreateAPIView):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
    
    
def category_page(request):
    categories = ProductCategory.objects.prefetch_related('products')
    return render(request, 'catalog/categories.html', {'categories': categories})

def api_frontend_page(request):
    return render(request, 'catalog/api_frontend.html')

def product_create_page(request):
    return render(request, 'catalog/product_create.html')

def admin_panel(request):
    return render(request, 'catalog/admin_panel.html')

def api_tester(request):
    return render(request, 'catalog/api_tester.html')

def api_directory(request):
    base_url = request.build_absolute_uri("/")[:-1]
    # example: http://127.0.0.1:8000

    apis = [
        {
            "module": "Products",
            "url": f"{base_url}/api/products/",
            "method": "GET",
            "desc": "Get all products"
        },
        {
            "module": "Products",
            "url": f"{base_url}/api/products/create/",
            "method": "POST",
            "desc": "Create new product"
        },
        {
            "module": "Products",
            "url": f"{base_url}/api/products/update/{'{id}'}/",
            "method": "PUT",
            "desc": "Update product by ID"
        },
        {
            "module": "Products",
            "url": f"{base_url}/api/products/delete/{'{id}'}/",
            "method": "DELETE",
            "desc": "Delete product by ID"
        },
        {
            "module": "Categories",
            "url": f"{base_url}/api/categories/",
            "method": "GET",
            "desc": "Get all categories"
        },
        {
            "module": "Categories",
            "url": f"{base_url}/api/categories/create/",
            "method": "POST",
            "desc": "Create new category"
        },
    ]

    return render(request, "catalog/api_directory.html", {"apis": apis})

