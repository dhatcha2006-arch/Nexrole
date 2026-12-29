def register_exception_handlers(app):
    @app.errorhandler(Exception)
    def _handle_unexpected(err):
        return {'error': 'Internal server error'}, 500
