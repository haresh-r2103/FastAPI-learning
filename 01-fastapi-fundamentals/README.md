# 01 — FastAPI Fundamentals

This section documents the first steps in building HTTP APIs with FastAPI.

## Progress

| Topic | Status | Notes |
|---|---|---|
| FastAPI application and first endpoint | ✅ Completed | [01 — Introduction](01-fastapi-introduction/README.md) |
| GET endpoints and response data | ✅ Completed | Covered in the introduction |
| Query parameters | ✅ Completed | [02 — Query Parameters](02-query-parameters/README.md) |
| Path parameters | ⬜ Next | Fetch a single job by ID |
| Request body and POST | ⬜ Not started | Create a job |
| Pydantic models | ⬜ Not started | Validate request data |
| PUT, PATCH and DELETE | ⬜ Not started | Complete CRUD operations |
| Status codes and exception handling | ⬜ Not started | Handle invalid and missing resources |
| Response models | ⬜ Not started | Define API response contracts |
| APIRouter and project structure | ⬜ Not started | Split the API into modules |
| Dependency injection | ⬜ Not started | Reuse shared logic and resources |
| Async vs sync endpoints | ⬜ Not started | Understand execution behaviour |

## Learning method

For every topic:
1. Understand the concept and where it is used.
2. Implement a small example.
3. Add the feature to the Job Portal API.
4. Record mistakes, debugging notes, and takeaways.
5. Complete the practical checklist before moving on.

## Running the examples

Install dependencies:

```bash
pip install fastapi uvicorn
```

Run an example from its directory:

```bash
uvicorn main:app --reload
```

Open the interactive API documentation at `http://127.0.0.1:8000/docs`.
