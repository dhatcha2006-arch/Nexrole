def error_payload(message: str, code: str = 'BAD_REQUEST') -> dict:
    return {'error': {'code': code, 'message': message}}
