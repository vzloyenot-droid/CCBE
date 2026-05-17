def format_duration(seconds: int) -> str:
    if seconds is None or seconds < 0:
        return "—"
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"
def mask_string(val: str, show_full: bool = False) -> str:
    if show_full or not val:
        return val
    if len(val) <= 8:
        return val[:2] + "•••" + val[-2:] if len(val) > 4 else "••••"
    return val[:4] + "••••••••" + val[-4:]
