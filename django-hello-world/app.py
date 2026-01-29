from django.conf import settings
from django.http import HttpRequest, JsonResponse
from django.core.handlers import asgi
from django.urls import path

if not settings.configured:
    settings.configure(
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=["*"],
        DEBUG=True,
    )


def hello_world(
    request: HttpRequest,
) -> JsonResponse:
    name = request.GET.get("name", "World")
    return JsonResponse(
        {
            "message": f"Hello, {name}!",
            "source": "Django-Hello-World",
        }
    )


urlpatterns = [
    path("", hello_world),
]

app = asgi.ASGIHandler()
