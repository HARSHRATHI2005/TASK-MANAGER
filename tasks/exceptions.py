
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        return None

    status_code = response.status_code

    if status_code == 400:
        message = "Validation failed"
    elif status_code == 404:
        message = "Resource not found"
    elif status_code == 401:
        message = "Authentication required"
    elif status_code == 403:
        message = "Permission denied"
    else:
        message = "Request failed"

    response.data = {
        "success": False,
        "status_code": status_code,
        "message": message,
        "errors": response.data
    }

    return response
