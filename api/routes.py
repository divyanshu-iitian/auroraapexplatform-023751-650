from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

# Import necessary modules and services
from core.services import ProjectService
from api.serializers import ProjectDTO

# Create an instance of the router
project_router = APIRouter(tags=["Projects"])

# Define a request body model
class ProjectRequest(BaseModel):
    project_id: str
    data: dict

# Define a response body model
class ProjectResponse(BaseModel):
    project_id: str
    status: str

# Route to create a new project
@project_router.post("/projects/", response_model=ProjectResponse, tags=["Projects"])
async def create_project(request: ProjectRequest):
    try:
        # Call the service to create a new project
        project_service = ProjectService()
        project_service.create_project(request.project_id, request.data)
        return {"project_id": request.project_id, "status": "success"}
    except Exception as e:
        # Handle exceptions and return an error response
        error_message = str(e)
        raise HTTPException(status_code=400, detail=error_message)

# Route to get a project by ID
@project_router.get("/projects/{project_id}", response_model=ProjectDTO, tags=["Projects"])
async def get_project(project_id: str):
    try:
        # Call the service to get a project
        project_service = ProjectService()
        project = project_service.get_project(project_id)
        return project
    except Exception as e:
        # Handle exceptions and return an error response
        error_message = str(e)
        raise HTTPException(status_code=404, detail=error_message)

# Route to update an existing project
@project_router.put("/projects/{project_id}", response_model=ProjectResponse, tags=["Projects"])
async def update_project(request: ProjectRequest, project_id: str):
    try:
        # Call the service to update a project
        project_service = ProjectService()
        project_service.update_project(project_id, request.data)
        return {"project_id": request.project_id, "status": "success"}
    except Exception as e:
        # Handle exceptions and return an error response
        error_message = str(e)
        raise HTTPException(status_code=400, detail=error_message)

# Route to delete a project
@project_router.delete("/projects/{project_id}", response_model=ProjectResponse, tags=["Projects"])
async def delete_project(project_id: str):
    try:
        # Call the service to delete a project
        project_service = ProjectService()
        project_service.delete_project(project_id)
        return {"project_id": project_id, "status": "success"}
    except Exception as e:
        # Handle exceptions and return an error response
        error_message = str(e)
        raise HTTPException(status_code=400, detail=error_message)

# Route to list all projects
@project_router.get("/projects/", response_model=List[ProjectDTO], tags=["Projects"])
async def list_projects():
    try:
        # Call the service to list all projects
        project_service = ProjectService()
        projects = project_service.list_projects()
        return projects
    except Exception as e:
        # Handle exceptions and return an error response
        error_message = str(e)
        raise HTTPException(status_code=400, detail=error_message)