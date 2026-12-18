"""Base class for people in NexusPM."""


class Person:
    """Represent a person with validated name and email details."""

    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email

    @property
    def name(self) -> str:
        """Return the person's name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Validate and update the person's name."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self) -> str:
        """Return the person's email address."""
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        """Validate and normalize an email address."""
        if not isinstance(value, str) or "@" not in value or "." not in value.split("@")[-1]:
            raise ValueError("Enter a valid email address.")
        self._email = value.strip().lower()

    def __str__(self) -> str:
        """Return a readable person description."""
        return f"{self.name} <{self.email}>"
