from rest_framework import viewsets
from .models import IceCream
from .serializer import IceCreamSerializer

class IceCreamViewSet(viewsets.ModelViewSet):
    queryset = IceCream.objects.all()
    serializer_class = IceCreamSerializer