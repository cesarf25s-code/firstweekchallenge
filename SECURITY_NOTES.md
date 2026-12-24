# Security Baseline

Date: 2026-12-22

- `GET /recipes`: Anonymous request returned the recipe collection successfully.
- `POST /recipes`: Anonymous request returned `201 CREATED` and created disposable recipe ID 4.
- `PATCH /recipes/4`: Anonymous request returned `200 OK`; the recipe title changed.
- `DELETE /recipes/4`: Anonymous request returned `204 NO CONTENT`; a later `GET /recipes/4` reported the recipe was not found.


