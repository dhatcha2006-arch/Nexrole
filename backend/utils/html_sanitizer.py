import html

def strip_unsafe_html(text: str) -> str:
    return html.escape(text or '')
