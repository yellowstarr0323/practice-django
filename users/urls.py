from django.urls import path

from .views import UsersDetailView, UsersView

urlpatterns = [
    path("", UsersView.as_view()),
    path("<int:pk>/", UsersDetailView.as_view()),
]
