def resolve_sort_column(col: str, allowed: set[str], default: str = 'id') -> str:
    return col if col in allowed else default
