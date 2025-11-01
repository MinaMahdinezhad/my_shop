from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = "account"   # خیلی مهم

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(), name="login"),
    path('logout/', auth_views.LogoutView.as_view(), name="logout"),
    # path('logout/', views.log_out, name="logout"),
    path('profile/', views.profile, name="profile"),
    path('cancel/<int:order_id>/', views.cancel_order, name='cancel_order'),
]