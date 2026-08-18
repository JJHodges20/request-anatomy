# Request Anatomy Lab

A Python project that explores the full anatomy of **HTTP requests and responses** using the `requests` library and the JSONPlaceholder REST API.

## Overview

This project makes three different API requests and examines the information sent between the client and server.

The script demonstrates:

1. **GET** — Retrieve a specific user
2. **POST** — Create a simulated new post
3. **PATCH** — Update the title of an existing post

For each transaction, the program displays both the request and response details.

## Information Displayed

### Request

- HTTP method
- URL
- Request headers
- Request body, when applicable

### Response

- HTTP status code and reason
- Response time in milliseconds
- `Content-Type`
- `Content-Length`
- `ETag`
- `Cache-Control`
- Response body

JSON request and response bodies are formatted for readability, and long responses are truncated when necessary.

## Technologies Used

- Python
- `requests`
- JSON
- REST APIs
- JSONPlaceholder

## Setup

Make sure your virtual environment is activated, then install the project requirements:

```bash
python -m pip install -r requirements.txt
```

The project requires:

```text
requests>=2.31
```

Python's `json` module is part of the standard library and does not need to be installed separately.

## Running the Project

Run the script from the project directory:

```bash
python request_anatomy.py
```

## API Requests

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/users/1` | Retrieve a specific user |
| `POST` | `/posts` | Create a simulated post |
| `PATCH` | `/posts/1` | Partially update an existing post |

## Key Concepts Practiced

This project demonstrates:

- HTTP request and response structure
- Request and response headers
- JSON request bodies
- JSON response bodies
- HTTP status codes and reason phrases
- GET, POST, and PATCH methods
- Measuring API response time
- Formatting JSON with Python
- Handling request errors and timeouts
- Inspecting API transactions for debugging

## JSONPlaceholder Note

JSONPlaceholder is a free sandbox REST API used for testing and learning.

Operations such as `POST` and `PATCH` return realistic responses, but changes are not permanently stored on the server.

## Purpose

The goal of this exercise is to understand what happens behind the scenes during an HTTP transaction. Inspecting the complete request and response helps build the debugging skills needed when working with real-world APIs.