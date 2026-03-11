from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    settings_json: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    settings_json: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    status: Optional[str]=None
    color_code: Optional[str]=None
    total_estimated_time: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    status: Optional[str]=None
    color_code: Optional[str]=None
    total_estimated_time: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    estimated_time_minutes: Optional[Union[int, float]]=None
    scheduled_start_time: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    estimated_time_minutes: Optional[Union[int, float]]=None
    scheduled_start_time: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    class Config:
        from_attributes = True


class FocusSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    task_id: Optional[Union[int, float]]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    duration_minutes: Optional[Union[int, float]]=None
    session_type: Optional[str]=None
    interrupted: Optional[Union[int, float]]=None


class ReadFocusSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    task_id: Optional[Union[int, float]]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    duration_minutes: Optional[Union[int, float]]=None
    session_type: Optional[str]=None
    interrupted: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostFocusSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    task_id: Optional[Union[int, float]]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    duration_minutes: Optional[Union[int, float]]=None
    session_type: Optional[str]=None
    interrupted: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFocusSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    task_id: Optional[Union[int, float]]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    duration_minutes: Optional[Union[int, float]]=None
    session_type: Optional[str]=None
    interrupted: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    status: Optional[str]=None
    color_code: Optional[str]=None
    total_estimated_time: Optional[Union[int, float]]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    status: Optional[str]=None
    color_code: Optional[str]=None
    total_estimated_time: Optional[Union[int, float]]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    estimated_time_minutes: Optional[Union[int, float]]=None
    scheduled_start_time: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    project_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    estimated_time_minutes: Optional[Union[int, float]]=None
    scheduled_start_time: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    settings_json: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    settings_json: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteFocusSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_focus_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for get_task_tags_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFocusSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_focus_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskTagsTaskIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_tags_task_id"""
    task_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
