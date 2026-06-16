from __future__ import annotations

import base64
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from .errors import PostscaleValidationError

MAX_ATTACHMENTS_PER_EMAIL = 10
MAX_ATTACHMENT_BYTES = 25 * 1024 * 1024
MAX_TOTAL_ATTACHMENT_BYTES = 50 * 1024 * 1024


def attachment_from_file(
    path: str | Path,
    content_type: str = "application/octet-stream",
) -> dict[str, str]:
    file_path = Path(path)
    return attachment_from_bytes(file_path.name, file_path.read_bytes(), content_type)


def attachment_from_bytes(
    filename: str,
    data: bytes | bytearray | memoryview,
    content_type: str = "application/octet-stream",
) -> dict[str, str]:
    return {
        "filename": filename,
        "content": base64.b64encode(bytes(data)).decode("ascii"),
        "content_type": content_type,
    }


def validate_attachments(attachments: list[Mapping[str, Any]] | None) -> None:
    if not attachments:
        return

    if len(attachments) > MAX_ATTACHMENTS_PER_EMAIL:
        raise PostscaleValidationError(
            f"Postscale supports at most {MAX_ATTACHMENTS_PER_EMAIL} attachments per email."
        )

    total = 0
    for index, attachment in enumerate(attachments):
        if not attachment.get("filename"):
            raise PostscaleValidationError(f"attachments[{index}].filename is required.")
        content = attachment.get("content")
        if not isinstance(content, str) or not content:
            raise PostscaleValidationError(f"attachments[{index}].content is required.")

        try:
            decoded = base64.b64decode(_strip_data_url(content), validate=True)
        except Exception as exc:
            raise PostscaleValidationError(
                f"attachments[{index}].content must be valid base64."
            ) from exc

        size = len(decoded)
        if size > MAX_ATTACHMENT_BYTES:
            raise PostscaleValidationError(
                f"attachments[{index}] exceeds the 25 MB per-attachment limit."
            )
        total += size

    if total > MAX_TOTAL_ATTACHMENT_BYTES:
        raise PostscaleValidationError("Attachments exceed the 50 MB total message limit.")


def _strip_data_url(value: str) -> str:
    return value.rsplit(",", 1)[-1] if "," in value else value
