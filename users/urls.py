from django.urls import path
from .views import WorkerListView

urlpatterns = [
    path("workers/", WorkerListView.as_view(), name="workers-list"),
]