from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass
class TextBoxFormData:
    full_name: str
    email: str
    current_address: str
    permanent_address: str


Gender = Literal["male", "female", "other"]
Hobby = Literal["sports", "reading", "music"]


@dataclass
class PracticeFormData:
    first_name: str
    last_name: str
    email: str
    gender: Gender
    mobile: str
    date_of_birth: str
    hobbies: list[Hobby]
    address: str
    state: str
    city: str


@dataclass
class LoginCredentials:
    user_name: str
    password: str


def create_text_box_data(overrides: dict | None = None) -> TextBoxFormData:
    data = TextBoxFormData(
        full_name="John Doe",
        email="john@example.com",
        current_address="123 Main St",
        permanent_address="456 Oak Ave",
    )
    if overrides:
        for k, v in overrides.items():
            setattr(data, k, v)
    return data


def create_practice_form_data(overrides: dict | None = None) -> PracticeFormData:
    data = PracticeFormData(
        first_name="John",
        last_name="Doe",
        email="john.doe@example.com",
        gender="male",
        mobile="9876543210",
        date_of_birth="1995-05-15",
        hobbies=["sports"],
        address="123 Main Street, City",
        state="NCR",
        city="Delhi",
    )
    if overrides:
        for k, v in overrides.items():
            setattr(data, k, v)
    return data


def create_login_credentials(overrides: dict | None = None) -> LoginCredentials:
    data = LoginCredentials(
        user_name="invaliduser",
        password="wrongpassword",
    )
    if overrides:
        for k, v in overrides.items():
            setattr(data, k, v)
    return data
