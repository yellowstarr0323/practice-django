from django.urls import path
from .views import UsersView, UsersDetailView

urlpatterns = [
    path('users/', UsersView.as_view()),
    path('users/<int:pk>/', UsersDetailView.as_view()),
]