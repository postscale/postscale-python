from __future__ import annotations

from typing import Any, Dict, List, Optional


class APIResponse:
    """A lightweight response object that provides attribute access to API response data.

    Allows accessing response fields as attributes (e.g., ``response.message_id``)
    while also supporting dictionary-style access (e.g., ``response["message_id"]``).
    """

    def __init__(self, data: Dict[str, Any]) -> None:
        self._data = data

    def __getattr__(self, name: str) -> Any:
        try:
            value = self._data[name]
        except KeyError:
            raise AttributeError(
                f"'{type(self).__name__}' object has no attribute '{name}'"
            ) from None
        if isinstance(value, dict):
            return APIResponse(value)
        if isinstance(value, list):
            return [APIResponse(item) if isinstance(item, dict) else item for item in value]
        return value

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __contains__(self, key: str) -> bool:
        return key in self._data

    def __repr__(self) -> str:
        return f"APIResponse({self._data!r})"

    def __str__(self) -> str:
        return str(self._data)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, APIResponse):
            return self._data == other._data
        return NotImplemented

    def get(self, key: str, default: Any = None) -> Any:
        """Get a value by key with an optional default."""
        value = self._data.get(key, default)
        if isinstance(value, dict):
            return APIResponse(value)
        return value

    def to_dict(self) -> Dict[str, Any]:
        """Return the raw dictionary data."""
        return self._data

    def keys(self) -> Any:
        """Return the keys of the underlying data."""
        return self._data.keys()

    def values(self) -> Any:
        """Return the values of the underlying data."""
        return self._data.values()

    def items(self) -> Any:
        """Return the items of the underlying data."""
        return self._data.items()


class PaginatedResponse(APIResponse):
    """A response object for paginated list endpoints.

    Provides the same attribute access as ``APIResponse``, plus convenience
    properties for pagination metadata and iterating over items.
    """

    @property
    def data(self) -> List[APIResponse]:
        """Return the list of items in the response."""
        raw = self._data.get("data", self._data.get("items", []))
        return [APIResponse(item) if isinstance(item, dict) else item for item in raw]

    @property
    def total(self) -> Optional[int]:
        """Return the total number of items, if provided by the API."""
        return self._data.get("total")

    @property
    def limit(self) -> Optional[int]:
        """Return the limit used in the request."""
        return self._data.get("limit")

    @property
    def offset(self) -> Optional[int]:
        """Return the offset used in the request."""
        return self._data.get("offset")

    def __iter__(self):  # type: ignore[override]
        return iter(self.data)

    def __len__(self) -> int:
        return len(self.data)
