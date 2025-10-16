# urls.py (inside your app)
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.SignupView, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='resume/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('cvs/', views.cv_list, name='cv_list'),
    path('cv/create/', views.cv_create, name='cv_create'),
    path('cv/<int:pk>/add/', views.cv_add, name='cv_add'),
    path('cv/<int:pk>/edit/', views.cv_edit, name='cv_edit'),
    path('cv/<int:pk>/', views.cv_detail, name='cv_detail'),
    path('cv/<int:pk>/pdf/', views.cv_pdf, name='cv_pdf'),
    path('cv/<int:pk>/delete/', views.cv_delete, name='cv_delete'),
]
