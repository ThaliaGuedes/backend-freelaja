from rest_framework.generics import ListAPIView
from .models import User
from .serializers import WorkerSerializer


class WorkerListView(ListAPIView):
    serializer_class = WorkerSerializer

    def get_queryset(self):
        city = self.request.query_params.get("city")
        qs = User.objects.filter(role="worker")

        if city:
            qs = qs.filter(city__iexact=city)

        return qs


from django.shortcuts import render

# Create your views here.
