import html

def sanitize_metadata(title: str, description: str) -> dict:
    return {'title': html.escape((title or '')[:120]), 'description': html.escape((description or '')[:300])}
