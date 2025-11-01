from django.urls import path
from . import views


app_name = 'shop'

urlpatterns = [
    path('', views.index, name='index'),
    path('products/', views.product_list, name='product_list'),
    path('products/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('product/<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
    path('product/<int:id>/<slug:slug>/comment', views.product_comment, name='product_comment'),
    path('ticket', views.ticket, name='ticket'),
    path('search', views.product_search, name='product_search'),


]
