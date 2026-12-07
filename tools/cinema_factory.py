"""Submit a prepared Era Cinema Factory shot to a ComfyUI worker."""

import json
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import Request, urlopen


def render_shot(worker_url, workflow_path, shot_id, timeout):
    """Queue once and return the completed ComfyUI history entry."""
    endpoint = urlsplit(worker_url)
    if (endpoint.scheme not in {"http", "https"} or not endpoint.hostname
            or endpoint.username is not None or endpoint.query or endpoint.fragment):
        raise RuntimeError("Use an HTTP(S) worker URL without credentials, query, or fragment")

    try:
        prompt = json.loads(workflow_path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        raise RuntimeError(f"Cannot read workflow JSON: {exc}") from exc
    if not isinstance(prompt, dict) or not prompt or any(
        not isinstance(node, dict) or not isinstance(node.get("class_type"), str)
        or not isinstance(node.get("inputs"), dict) for node in prompt.values()
    ):
        raise RuntimeError("Export the ComfyUI workflow in API format")

    deadline = time.monotonic() + timeout

    def request(path, payload=None):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise RuntimeError("Timed out waiting for the worker")
        data = None if payload is None else json.dumps(payload).encode("utf-8")
        req = Request(
            worker_url.rstrip("/") + path, data=data,
            headers={"Content-Type": "application/json"},
        )
        try:
            with urlopen(req, timeout=min(remaining, 10)) as response:
                result = json.load(response)
        except HTTPError as exc:
            raise RuntimeError(f"ComfyUI {path} returned HTTP {exc.code}") from exc
        except (URLError, OSError, ValueError) as exc:
            raise RuntimeError(f"ComfyUI {path} request failed: {exc}") from exc
        if not isinstance(result, dict):
            raise RuntimeError(f"Unexpected response from ComfyUI {path}")
        return result

    request("/system_stats")
    queued = request("/prompt", {"prompt": prompt})
    prompt_id = queued.get("prompt_id")
    if not isinstance(prompt_id, str) or not prompt_id:
        raise RuntimeError("ComfyUI did not return a prompt ID")

    path = "/history/" + quote(prompt_id, safe="")
    try:
        while True:
            history = request(path).get(prompt_id)
            if history is not None:
                status = history.get("status", {})
                if status.get("status_str") != "success" or not status.get("completed"):
                    raise RuntimeError("ComfyUI reported a failed or incomplete render")
                return {"shot_id": shot_id, "prompt_id": prompt_id, "outputs": history.get("outputs", {})}
            time.sleep(max(0, min(2, deadline - time.monotonic())))
    except RuntimeError as exc:
        raise RuntimeError(f"Shot {shot_id}, worker prompt {prompt_id}: {exc}") from exc
