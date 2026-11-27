
import hashlib
import json

from rest_framework.exceptions import APIException


# In-memory storage: suitable for a single-process development demo.
IDEMPOTENCY_STORE = {}


class IdempotencyConflict(APIException):
    status_code = 422
    default_detail = "Idempotency key was already used with a different request."


def get_idempotency_response(key, data):
    if not key:
        return None

    body_hash = hashlib.sha256(
        json.dumps(data, sort_keys=True, default=str).encode()
    ).hexdigest()

    previous = IDEMPOTENCY_STORE.get(key)

    if previous:
        if previous["hash"] != body_hash:
            raise IdempotencyConflict()

        return previous["response"]

    return body_hash


def save_idempotency_response(key, body_hash, response):
    if key:
        IDEMPOTENCY_STORE[key] = {
            "hash": body_hash,
            "response": response
        }


def build_subtasks(title):
    # Simple deterministic task breakdown.
    return [
        {
            "title": f"Plan: {title}",
            "description": "Prepare a plan for this task.",
            "priority": "medium"
        },
        {
            "title": f"Execute: {title}",
            "description": "Complete the main work.",
            "priority": "medium"
        },
        {
            "title": f"Review: {title}",
            "description": "Review and verify completion.",
            "priority": "low"
        }
    ]
