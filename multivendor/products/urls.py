from . import views
from django.urls import path
urlpatterns = [
    path('', views.index,name='index'),
    path('dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
    # Product CRUD
    path('add/', views.add_product, name='add_product'),
    path('product/edit/<int:pk>/', views.edit_product, name='edit_product'),
    path('product/delete/<int:pk>/', views.delete_product, name='delete_product'),
]
