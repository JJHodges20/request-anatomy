"""
Exercise: Request Anatomy Lab
Module 4 — REST API Fundamentals
Lesson 5 — Practice Exercise

Objective:
Inspect the full anatomy of HTTP requests and responses.
Understanding this structure is essential for debugging API issues.
"""

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"


def print_separator(title):
    """Print a section separator."""
    print(f"\n{'=' * 55}")
    print(f"  {title}")
    print("=" * 55)


def display_anatomy(response, label):
    """Display the full anatomy of a request/response pair."""

    req = response.request

    # ========================================================
    # REQUEST
    # ========================================================

    print("\n--- REQUEST ---")

    # Method and URL
    print(f"Method: {req.method}")
    print(f"URL:    {req.url}")

    # Request headers
    print("\nHeaders:")
    for key, value in req.headers.items():
        print(f"  {key}: {value}")

    # Request body
    print("\nBody:")

    if req.body:
        try:
            # Request bodies may be stored as bytes
            if isinstance(req.body, bytes):
                body = req.body.decode("utf-8")
            else:
                body = req.body

            parsed_body = json.loads(body)
            print(json.dumps(parsed_body, indent=2))

        except (json.JSONDecodeError, TypeError):
            print(req.body)

    else:
        print("  (No request body)")

    # ========================================================
    # RESPONSE
    # ========================================================

    print("\n--- RESPONSE ---")

    # Status code and reason
    print(f"Status: {response.status_code} {response.reason}")

    # Elapsed time
    elapsed_ms = response.elapsed.total_seconds() * 1000
    print(f"Elapsed: {elapsed_ms:.2f} ms")

    # Key response headers
    print("\nKey Headers:")

    key_headers = [
        "Content-Type",
        "Content-Length",
        "ETag",
        "Cache-Control",
    ]

    for header in key_headers:
        value = response.headers.get(header, "Not provided")
        print(f"  {header}: {value}")

    # Response body
    print("\nBody:")

    try:
        formatted_body = json.dumps(
            response.json(),
            indent=2
        )

    except requests.exceptions.JSONDecodeError:
        formatted_body = response.text

    # Truncate very long responses
    if len(formatted_body) > 500:
        formatted_body = formatted_body[:500] + "\n... [truncated]"

    print(formatted_body)


# ============================================================
# REQUEST 1: GET a specific user
# ============================================================

print_separator("REQUEST 1: GET /users/1")

try:
    response = requests.get(
        f"{BASE_URL}/users/1",
        timeout=10
    )

    display_anatomy(
        response,
        "GET /users/1"
    )

except requests.RequestException as error:
    print(f"Request failed: {error}")


# ============================================================
# REQUEST 2: POST a new post
# ============================================================

print_separator("REQUEST 2: POST /posts")

new_post = {
    "title": "Learning Request Anatomy",
    "body": "This post was created while practicing HTTP requests.",
    "userId": 1,
}

try:
    response = requests.post(
        f"{BASE_URL}/posts",
        json=new_post,
        timeout=10
    )

    display_anatomy(
        response,
        "POST /posts"
    )

except requests.RequestException as error:
    print(f"Request failed: {error}")


# ============================================================
# REQUEST 3: PATCH an existing post
# ============================================================

print_separator("REQUEST 3: PATCH /posts/1")

updated_data = {
    "title": "Updated Title"
}

try:
    response = requests.patch(
        f"{BASE_URL}/posts/1",
        json=updated_data,
        timeout=10
    )

    display_anatomy(
        response,
        "PATCH /posts/1"
    )

except requests.RequestException as error:
    print(f"Request failed: {error}")