from django.urls import path
from items import views

urlpatterns = [
    path('', views.read_students, name='read'),
    path('create/', views.create_student, name='create'),
    path('update/<int:id>/', views.update_student, name='update'),
    path('delete/<int:id>/', views.delete_student, name='delete'),
]
