from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "ok", "version": "v1"})


@login_required
def profile(request):
    return JsonResponse(
        {
            "id": request.user.id,
            "username": request.user.username,
            "role": request.user.role,
        }
    )
