def serialize_public_career(career: dict) -> dict:
    return {'id': career.get('id'), 'title': career.get('title'), 'summary': career.get('summary', '')}
