"""Reusable validation and lookup helpers."""


def find_by_name(records: dict, name: str, attribute: str):
    """Find a record by a case-insensitive attribute value."""
    matches = [record for record in records.values()
               if getattr(record, attribute).casefold() == name.casefold()]
    if not matches:
        raise ValueError(f"No {attribute.replace('_', ' ')} found matching '{name}'.")
    if len(matches) > 1:
        raise ValueError(f"More than one match for '{name}'. Use its ID instead.")
    return matches[0]


def require_text(value: str, field: str) -> str:
    """Return trimmed text or raise a useful validation error."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} cannot be empty.")
    return value.strip()
