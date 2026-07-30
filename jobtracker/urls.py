"""
URL configuration for jobtracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from applications.forms import StyledAuthenticationForm
from applications.views import signup
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from applications import views as app_views
from applications.views import ApplicationViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'applications', ApplicationViewSet, basename='application')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),

    path('', app_views.application_list, name='application_list'),
    path('add/', app_views.application_create, name='application_create'),
    path('edit/<int:pk>/', app_views.application_update, name='application_update'),
    path('delete/<int:pk>/', app_views.application_delete, name='application_delete'),

    path('accounts/login/', auth_views.LoginView.as_view(template_name='applications/login.html', authentication_form=StyledAuthenticationForm), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('accounts/signup/', signup, name='signup'),
]