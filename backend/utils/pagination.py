def sanitize_page_params(page=1, per_page=20, max_per_page=100):
    p = max(1, int(page or 1))
    pp = min(max_per_page, max(1, int(per_page or 20)))
    return p, pp
