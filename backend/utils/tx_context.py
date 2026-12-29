from contextlib import contextmanager

@contextmanager
def safe_transaction(session):
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
