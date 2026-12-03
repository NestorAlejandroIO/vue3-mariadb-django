from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import ManMaestro
from .serializers import crear_serializer


class TablaPruebaViewSet(ModelViewSet):
    queryset = ManMaestro.objects.all()
    serializer_class = crear_serializer(ManMaestro)
    permission_classes = [IsAuthenticated]