from .models import SiteVisit


class VisitLoggingMiddleware:
    """Middleware to log every page visit for analytics."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Skip static/media and admin ajax requests
        path = request.path
        if not any(path.startswith(p) for p in ['/static/', '/media/', '/favicon.ico']):
            try:
                # Get client IP
                x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
                if x_forwarded_for:
                    ip = x_forwarded_for.split(',')[0].strip()
                else:
                    ip = request.META.get('REMOTE_ADDR')

                SiteVisit.objects.create(
                    path=path,
                    ip_address=ip,
                    user=request.user if request.user.is_authenticated else None
                )
            except Exception:
                pass  # Don't break the site if logging fails

        return response
