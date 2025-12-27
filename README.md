# API to API Experiment

This is a simple experiment project using FastAPI to proxy HTTP requests to other APIs.

## Description

The application provides endpoints to perform GET, POST, PUT, PATCH, and DELETE requests to external URLs. It also has a default GET endpoint that fetches random jokes from the Official Joke API.


## Endpoints

- `GET /`: Fetches a random joke from the Official Joke API.
- `POST /`: Takes a URL and performs a GET request to it.
- `POST /post`: Takes a URL and data, performs a POST request.
- `PUT /put`: Takes a URL and data, performs a PUT request.
- `PATCH /patch`: Takes a URL and data, performs a PATCH request.
- `DELETE /delete`: Takes a URL and performs a DELETE request.

## Models

- `Url`: Contains a `url` string.
- `POSTCreds`: Contains `url` string and `data` dict.

