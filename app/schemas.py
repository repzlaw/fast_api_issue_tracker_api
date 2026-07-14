from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional


class IssueStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    CLOSED = "closed"


class IssuePriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3, max_length=500)
    priority: IssuePriority = Field(default=IssuePriority.MEDIUM)


class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)
    status: Optional[IssueStatus] = Field(default=None)
    priority: Optional[IssuePriority] = Field(default=None)


class IssueResponse(BaseModel):
    id: str
    title: str
    description: str
    status: IssueStatus
    priority: IssuePriority
