import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import IssueCreate, IssueResponse, IssueStatus, IssueUpdate
from app.storage import load_data, save_data

router = APIRouter(prefix="/issues", tags=["issues"])


@router.get("/", response_model=list[IssueResponse])
def get_issues():
    """Retrieve all issues."""
    return load_data()


@router.post("/", response_model=IssueResponse,
             status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate):
    """Create a new issue."""
    issues = load_data()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "status": IssueStatus.OPEN,
        "priority": payload.priority.value,
    }
    issues.append(new_issue)
    save_data(issues)

    return new_issue


@router.get("/{issue_id}", response_model=IssueResponse)
def get_issue(issue_id: str):
    """Retrieve a specific issue by ID."""
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.put("/{issue_id}", response_model=IssueResponse)
def update_issue(issue_id: str, payload: IssueUpdate):
    """Update an existing issue."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            updated_issue = {
                "id": issue_id,
                "title": payload.title if payload.title is not None else
                issue["title"],
                "description": payload.description if payload.description
                is not None else issue["description"],
                "status": issue["status"],
                "priority": payload.priority.value if payload.priority
                is not None else issue["priority"],
            }
            issues[index] = updated_issue
            save_data(issues)
            return updated_issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: str):
    """Delete an issue by ID."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            del issues[index]
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")
