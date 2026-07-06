from fastapi import status


class UserError(Exception):
    status_code = status.HTTP_404_NOT_FOUND

    def __init__(self, message: str, **kwargs):
        self.message = message
        self.info = kwargs
