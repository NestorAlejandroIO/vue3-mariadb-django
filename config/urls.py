from django.contrib import admin
from django.apps import apps
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework.viewsets import ReadOnlyModelViewSet

from api.serializers import crear_serializer
from api.views import TablaPruebaViewSet


router = DefaultRouter()

for modelo in apps.get_app_config("api").get_models():
    if modelo.__name__ == "manactividades":
        continue

    serializer = crear_serializer(modelo)
    vista = type(
        f"{modelo.__name__}ReadOnlyViewSet",
        (ReadOnlyModelViewSet,),
        {
            "queryset": modelo.objects.all(),
            "serializer_class": serializer,
        },
    )
    router.register(
        modelo._meta.model_name,
        vista,
        basename=modelo._meta.label_lower.replace(".", "-"),
    )

router.register("tabla-prueba-escritura", TablaPruebaViewSet, basename="tabla-prueba-escritura")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]