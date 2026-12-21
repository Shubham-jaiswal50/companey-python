from functools import wraps
from django.http import HttpResponseForbidden

class RoleRequired:
    def __init__(self, allowed_roles: list):
        # 1. Decorator ke parameters yahan store hote hain
        self.allowed_roles = allowed_roles

    def __call__(self, view_func):
        # 2. Original view function yahan recieve hota hai
        @wraps(view_func)  # Keeps function name and metadata intact
        def wrapper(request, *args, **kwargs):
            
            # Logic: Check user role
            if request.user.is_authenticated and request.user.role in self.allowed_roles:
                return view_func(request, *args, **kwargs)
            
            return HttpResponseForbidden("Access Denied: Insufficient Role")
        
        return wrapper

# Django View par usage:
@RoleRequired(allowed_roles=['admin', 'manager'])
def dashboard_view(request):
    return HttpResponse("Welcome to Admin Dashboard!")        