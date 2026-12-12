
from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal

app = FastAPI(title="Job Application Tracker API")

# -----------------------------
# In-memory storage
# -----------------------------

applications = {}
next_application_id = 1

ApplicationStatus = Literal[
    "Applied",
    "Assessment",
    "Interview",
    "Offered",
    "Rejected",
    "Withdrawn"
]

# -----------------------------
# Pydantic Models
# -----------------------------

class ApplicationCreate(BaseModel):
    company: str = Field(min_length=2, max_length=100)
    role: str = Field(min_length=2, max_length=100)
    status: ApplicationStatus

    


class ApplicationUpdate(BaseModel):
    company: Optional[str] = Field(default=None, min_length=2, max_length=100)
    role: Optional[str] = Field(default=None, min_length=2, max_length=100)
    status: Optional[ApplicationStatus] = None
    


class ApplicationResponse(BaseModel):
    id: int
    company: str
    role: str
    status: ApplicationStatus
    




# POST
@app.post(
    "/applications",
    response_model=ApplicationResponse,
    status_code=201

)
def create_application(application: ApplicationCreate):
    global next_application_id

    new_application = {"id": next_application_id, **application.model_dump()}
    applications[next_application_id] = new_application
    next_application_id += 1
    return new_application


# GET
@app.get("/applications", response_model=list[ApplicationResponse], status_code=200)
def get_applications():
    return list(applications.values())


# SEARCH
@app.get("/applications/search", response_model=list[ApplicationResponse])
def search_applications(
    company: str | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    role: str | None = None
):
    results = list(applications.values)

    if company:
        results = [
            item for item in results
            if company.lower() in item["company"].lower()
        ]
    if status_filter:
        results = [
            item for item in results
            if status_filter.lower() in item["status"].lower()
        ]
    if role:
        results = [
            item for item in results
            if role.lower() in item["role"].lower()
        ]


    return results


# PUT
@app.put("/applications/{app_id}", response_model=ApplicationResponse)
def update_application(app_id: int, updated_data: ApplicationUpdate):
    application = applications.get(app_id)
    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    update_fields = updated_data.model_dump(exclude_unset=True)

    if not update_fields:
        raise HTTPException(
            status_code=400,
            detail="No update fields provided"
        )  
    application.update(update_fields)
    return application


# GET by id
@app.get("/applications/{application_id}", response_model=ApplicationResponse, status_code=200)
def get_application_id(application_id: int):
    applicaton = applications.get(application_id)

    if applicaton is None:
        raise HTTPException(
            status_code=404,
            detail="Appication not found"
        )

    

    return applicaton



# Search Query
@app.get(
    "/applications/search",
    response_model=list[ApplicationResponse]
)
def search_applications(
    company: str | None = None,
    status_filter: str | None = Query(default=None, alias="status"),
    role: str | None = None
):

    results = list(applications.values())

    if company:
        results = [
            item for item in results
            if company.lower() in item["company"].lower()
        ]

    if status_filter:
        results = [
            item for item in results
            if status_filter.lower() == item["status"].lower()
        ]

    if role:
        results = [
            item for item in results
            if role.lower() in item["role"].lower()
        ]

    return results