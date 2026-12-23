from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

USER_AGENT = "phd-research/0.1 (local PhD research workspace)"
DEFAULT_TIMEOUT = 30.0


class NetworkError(RuntimeError):
    """Raised when a literature API cannot be reached or returns an error."""


def build_url(url: str, params: dict[str, Any] | None = None) -> str:
    if not params:
        return url
    clean = {key: str(value) for key, value in params.items() if value is not None}
    if not clean:
        return url
    separator = "&" if "?" in url else "?"
    return url + separator + urlencode(clean)


def fetch_bytes(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = DEFAULT_TIMEOUT,
    max_bytes: int | None = None,
) -> bytes:
    final_url = build_url(url, params)
    request_headers = {"User-Agent": USER_AGENT}
    if headers:
        request_headers.update(headers)
    request = Request(final_url, headers=request_headers)  # noqa: S310 - fixed http(s) endpoints
    try:
        with urlopen(request, timeout=timeout) as response:  # noqa: S310
            data = response.read()
    except HTTPError as exc:
        detail = ""
        try:
            detail = exc.read(300).decode("utf-8", "replace").strip()
        except Exception:  # pragma: no cover - defensive best effort
            pass
        suffix = f" — {detail[:200]}" if detail else ""
        raise NetworkError(f"HTTP {exc.code} dla {final_url[:200]}{suffix}") from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise NetworkError(f"Błąd sieci dla {final_url[:200]}: {exc}") from exc
    if max_bytes is not None and len(data) > max_bytes:
        raise NetworkError(f"Odpowiedź większa niż {max_bytes} B: {final_url[:200]}")
    return data


def fetch_text(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> str:
    return fetch_bytes(url, params=params, headers=headers, timeout=timeout).decode(
        "utf-8", "replace"
    )


def fetch_json(
    url: str,
    *,
    params: dict[str, Any] | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> Any:
    return json.loads(fetch_text(url, params=params, timeout=timeout))
