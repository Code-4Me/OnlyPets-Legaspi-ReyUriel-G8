
from django.urls import path
from . import views

urlpatterns = [
    path('', views.pet_list, name='pet_list'),
    path('add/', views.pet_create, name='pet_create'),
    path('<int:pk>/edit/', views.pet_update, name='pet_update'),
    path('<int:pk>/delete/', views.pet_delete, name='pet_delete'),

    path('<int:pet_id>/records/', views.care_record_list, name='care_record_list'),
    path('<int:pet_id>/records/add/', views.care_record_create, name='care_record_create'),
    path('<int:pet_id>/records/<int:pk>/edit/', views.care_record_update, name='care_record_update'),
    path('<int:pet_id>/records/<int:pk>/delete/', views.care_record_delete, name='care_record_delete'),
]
