from django.urls import path

from .views import BoardsDetailView, BoardsListView

urlpatterns = [
    path("", BoardsListView.as_view()),
    path("<int:pk>/", BoardsDetailView.as_view()),
]
