from flask import jsonify

def ok(data=None, message='Success', status=200):
    return jsonify({'status': 'ok', 'message': message, 'data': data}), status

def fail(message='Error', status=400):
    return jsonify({'status': 'error', 'message': message}), status
