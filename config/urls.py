from django.urls import include, path

urlpatterns = [
    path("api/users/", include("users.urls")),
    path("api/boards/", include("boards.urls")),
]
