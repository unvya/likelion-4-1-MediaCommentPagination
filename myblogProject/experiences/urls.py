from django.contrib import admin
from django.urls import path
from experiences import views

urlpatterns = [
    path("", views.experience, name="experiences"),
    path("create/", views.create, name="create"),
    path("experience_detail/<int:id>/", views.experience_detail, name="experience_detail"),
    path("experience_update/<int:id>/", views.experience_update, name="experience_update"),
    path("experience_delete/<int:id>/", views.experience_delete, name="experience_delete"),

    path('create_comment/<int:id>/', views.create_comment, name='create_comment'),
    path('update_comment/<int:id>/<int:com_id>/', views.update_comment, name='update_comment'),
    path('delete_comment/<int:id>/<int:com_id>/', views.delete_comment, name='delete_comment'),

]