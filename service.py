from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_focus_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostFocusSessions,
):
    user_id: Union[int, float] = raw_data.user_id
    task_id: Union[int, float] = raw_data.task_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    duration_minutes: Union[int, float] = raw_data.duration_minutes
    session_type: str = raw_data.session_type
    interrupted: Union[int, float] = raw_data.interrupted

    record_to_be_added = {
        "task_id": task_id,
        "user_id": user_id,
        "end_time": end_time,
        "start_time": start_time,
        "interrupted": interrupted,
        "session_type": session_type,
        "duration_minutes": duration_minutes,
    }
    new_focus_sessions = models.FocusSessions(**record_to_be_added)
    db.add(new_focus_sessions)
    db.commit()
    db.refresh(new_focus_sessions)
    focus_sessions_inserted_record = new_focus_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_inserted_record": focus_sessions_inserted_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_focus_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        focus_sessions_deleted = record_to_delete.to_dict()
    else:
        focus_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_deleted": focus_sessions_deleted},
    }
    return res


async def get_task_tags(request: Request, db: Session):

    query = db.query(models.TaskTags)

    task_tags_all = query.all()
    task_tags_all = (
        [new_data.to_dict() for new_data in task_tags_all]
        if task_tags_all
        else task_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_all": task_tags_all},
    }
    return res


async def get_task_tags_task_id(
    request: Request, db: Session, task_id: Union[int, float]
):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    task_tags_one = query.first()

    task_tags_one = (
        (
            task_tags_one.to_dict()
            if hasattr(task_tags_one, "to_dict")
            else vars(task_tags_one)
        )
        if task_tags_one
        else task_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_one": task_tags_one},
    }
    return res


async def put_task_tags_task_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTaskTagsTaskId,
):
    task_id: Union[int, float] = raw_data.task_id
    tag_id: Union[int, float] = raw_data.tag_id

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))
    task_tags_edited_record = query.first()

    if task_tags_edited_record:
        for key, value in {"tag_id": tag_id, "task_id": task_id}.items():
            setattr(task_tags_edited_record, key, value)

        db.commit()

        db.refresh(task_tags_edited_record)

        task_tags_edited_record = (
            task_tags_edited_record.to_dict()
            if hasattr(task_tags_edited_record, "to_dict")
            else vars(task_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_edited_record": task_tags_edited_record},
    }
    return res


async def post_tags(
    request: Request,
    db: Session,
    raw_data: schemas.PostTags,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {"name": name, "user_id": user_id, "created_at": created_at}
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res


async def put_focus_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFocusSessionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    task_id: Union[int, float] = raw_data.task_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    duration_minutes: Union[int, float] = raw_data.duration_minutes
    session_type: str = raw_data.session_type
    interrupted: Union[int, float] = raw_data.interrupted

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))
    focus_sessions_edited_record = query.first()

    if focus_sessions_edited_record:
        for key, value in {
            "id": id,
            "task_id": task_id,
            "user_id": user_id,
            "end_time": end_time,
            "start_time": start_time,
            "interrupted": interrupted,
            "session_type": session_type,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(focus_sessions_edited_record, key, value)

        db.commit()

        db.refresh(focus_sessions_edited_record)

        focus_sessions_edited_record = (
            focus_sessions_edited_record.to_dict()
            if hasattr(focus_sessions_edited_record, "to_dict")
            else vars(focus_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_edited_record": focus_sessions_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_projects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def post_projects(
    request: Request,
    db: Session,
    raw_data: schemas.PostProjects,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    status: str = raw_data.status
    color_code: str = raw_data.color_code
    total_estimated_time: Union[int, float] = raw_data.total_estimated_time
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "user_id": user_id,
        "color_code": color_code,
        "created_at": created_at,
        "updated_at": updated_at,
        "total_estimated_time": total_estimated_time,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_projects_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProjectsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    status: str = raw_data.status
    color_code: str = raw_data.color_code
    total_estimated_time: Union[int, float] = raw_data.total_estimated_time
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "user_id": user_id,
            "color_code": color_code,
            "created_at": created_at,
            "updated_at": updated_at,
            "total_estimated_time": total_estimated_time,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()

        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def get_focus_sessions(request: Request, db: Session):

    query = db.query(models.FocusSessions)

    focus_sessions_all = query.all()
    focus_sessions_all = (
        [new_data.to_dict() for new_data in focus_sessions_all]
        if focus_sessions_all
        else focus_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_all": focus_sessions_all},
    }
    return res


async def post_tasks(
    request: Request,
    db: Session,
    raw_data: schemas.PostTasks,
):
    user_id: Union[int, float] = raw_data.user_id
    project_id: Union[int, float] = raw_data.project_id
    title: str = raw_data.title
    estimated_time_minutes: Union[int, float] = raw_data.estimated_time_minutes
    scheduled_start_time: str = convert_to_datetime(raw_data.scheduled_start_time)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "project_id": project_id,
        "scheduled_start_time": scheduled_start_time,
        "estimated_time_minutes": estimated_time_minutes,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTasksId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    project_id: Union[int, float] = raw_data.project_id
    title: str = raw_data.title
    estimated_time_minutes: Union[int, float] = raw_data.estimated_time_minutes
    scheduled_start_time: str = convert_to_datetime(raw_data.scheduled_start_time)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "user_id": user_id,
            "created_at": created_at,
            "project_id": project_id,
            "scheduled_start_time": scheduled_start_time,
            "estimated_time_minutes": estimated_time_minutes,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()

        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_projects(request: Request, db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    settings_json: str = raw_data.settings_json
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "settings_json": settings_json,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_projects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def get_tags(request: Request, db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def get_tags_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def put_tags_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTagsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()

        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def delete_tags_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res


async def get_tasks(request: Request, db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_focus_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FocusSessions)
    query = query.filter(and_(models.FocusSessions.id == id))

    focus_sessions_one = query.first()

    focus_sessions_one = (
        (
            focus_sessions_one.to_dict()
            if hasattr(focus_sessions_one, "to_dict")
            else vars(focus_sessions_one)
        )
        if focus_sessions_one
        else focus_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"focus_sessions_one": focus_sessions_one},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    settings_json: str = raw_data.settings_json
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "settings_json": settings_json,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_task_tags(
    request: Request,
    db: Session,
    raw_data: schemas.PostTaskTags,
):
    task_id: Union[int, float] = raw_data.task_id
    tag_id: Union[int, float] = raw_data.tag_id

    record_to_be_added = {"tag_id": tag_id, "task_id": task_id}
    new_task_tags = models.TaskTags(**record_to_be_added)
    db.add(new_task_tags)
    db.commit()
    db.refresh(new_task_tags)
    task_tags_inserted_record = new_task_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_inserted_record": task_tags_inserted_record},
    }
    return res


async def get_tasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def delete_task_tags_task_id(
    request: Request, db: Session, task_id: Union[int, float]
):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_tags_deleted = record_to_delete.to_dict()
    else:
        task_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_deleted": task_tags_deleted},
    }
    return res
