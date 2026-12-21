def requires_admin(func):
    def wrapper(user, *args, **kwargs):
        if user.role != 'admin':
            raise PermissionError("Access denied: Admins only.")
        return func(user, *args, **kwargs)
    return wrapper

@requires_admin
def delete_user(user, user_id):
    print(f"User {user_id} deleted!")

# Usage
class User:
    def __init__(self, role):
        self.role = role

admin_user = User(role='admin')
delete_user(admin_user, 42)  # Works fine

normal_user = User(role='user')
delete_user(normal_user, 42)  # Raises PermissionError