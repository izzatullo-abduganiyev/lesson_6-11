from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_xodim, name='create'),
    path('search/', views.search, name='search'),
    path("stat/", views.stat, name="stat"),
    path('xodimlar/<int:id>/', views.xodim, name='xodim'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('edit/<int:id>/', views.edit, name='edit'),
]
