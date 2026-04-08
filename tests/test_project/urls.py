from django.urls import path
from ninja import NinjaAPI

from django_graphrag.api import mount_index_routes

api = NinjaAPI()
mount_index_routes(api)

urlpatterns = [
    path("", api.urls),
]
