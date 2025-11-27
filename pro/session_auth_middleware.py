from django.utils.deprecation import MiddlewareMixin
from .models import regesteruser

class RegesterUserSessionMiddleware(MiddlewareMixin):
    """
    Custom middleware—store logged in regesteruser
    WITHOUT replacing request.user (Django admin will break).
    """
    def process_request(self, request):
        request.custom_user = None   # Always initialize

        user_id = request.session.get('user_id')
        if user_id:
            try:
                request.custom_user = regesteruser.objects.get(id=user_id)
            except regesteruser.DoesNotExist:
                request.custom_user = None
