from __future__ import annotations

from datetime import datetime
from typing import Any, List, Optional

from pydantic import BaseModel, Field


class NewPage(BaseModel):
    name: str
    mail: list[str]
    summary: Optional[str] = None


class User(BaseModel):
    id: str
    object: str


class Parent(BaseModel):
    data_source_id: str
    database_id: str
    type: str


class Relation(BaseModel):
    id: str


class Rollup(BaseModel):
    function: str
    number: float
    type: str


class DateInfo(BaseModel):
    end: Optional[str] = None
    start: str
    time_zone: Optional[str] = None


class People(BaseModel):
    id: str
    object: str


class SelectOption(BaseModel):
    color: str
    id: str
    name: str


class Annotations(BaseModel):
    bold: bool
    code: bool
    color: str
    italic: bool
    strikethrough: bool
    underline: bool


class Text(BaseModel):
    content: str
    link: Optional[Any] = None


class RichText(BaseModel):
    annotations: Annotations
    href: Optional[str] = None
    plain_text: str
    text: Text
    type: str


class Status(BaseModel):
    color: str
    id: str
    name: str


class MultiSelectOption(BaseModel):
    color: str
    id: str
    name: str


class Properties(BaseModel):
    blocked_by: Optional[dict] = Field(None, alias="Blocked By")
    completion: Optional[dict] = Field(None, alias="Completion")
    dates: Optional[dict] = Field(None, alias="Dates")
    is_blocking: Optional[dict] = Field(None, alias="Is Blocking")
    owner: Optional[dict] = Field(None, alias="Owner")
    priority: Optional[dict] = Field(None, alias="Priority")
    project_name: Optional[dict] = Field(None, alias="Project name")
    sign_off_project: Optional[dict] = Field(None, alias="Sign off project?")
    status: Optional[dict] = Field(None, alias="Status")
    summary: Optional[dict] = Field(None, alias="Summary")
    tasks: Optional[dict] = Field(None, alias="Tasks")
    mail: Optional[dict] = Field(None, alias="mail")


class Page(BaseModel):
    archived: bool
    cover: Optional[Any] = None
    created_by: User
    created_time: datetime
    icon: Optional[dict] = None
    id: str
    in_trash: bool
    is_locked: bool
    last_edited_by: User
    last_edited_time: datetime
    object: str
    parent: Parent
    properties: Properties
    public_url: Optional[str] = None
    url: str


class NotionAPIResponse(BaseModel):
    has_more: bool
    next_cursor: Optional[str] = None
    object: str
    results: List[Page]
    type: str
