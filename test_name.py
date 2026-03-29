import re

import pytest
import requests
from pydantic import BaseModel, Field, field_validator


class GeoSchema(BaseModel):
    lat: str = Field(
        ...,
        min_length=1,
        max_length=20,
        description="Latitude as string from API payload.",
    )
    lng: str = Field(
        ...,
        min_length=1,
        max_length=20,
        description="Longitude as string from API payload.",
    )

    @field_validator("lat", "lng")
    @classmethod
    def validate_coordinates(cls, value: str) -> str:
        try:
            coord = float(value)
        except ValueError as exc:
            raise ValueError("Coordinate must be a valid float-like string.") from exc

        if not -180 <= coord <= 180:
            raise ValueError("Coordinate must be in range [-180, 180].")
        return value


class AddressSchema(BaseModel):
    street: str = Field(..., min_length=1, max_length=100, description="Street name.")
    suite: str = Field(..., min_length=1, max_length=50, description="Suite/apartment.")
    city: str = Field(..., min_length=1, max_length=100, description="City name.")
    zipcode: str = Field(
        ...,
        min_length=3,
        max_length=20,
        description="Postal/zip code in textual format.",
    )
    geo: GeoSchema = Field(..., description="Nested geo coordinates.")


class CompanySchema(BaseModel):
    name: str = Field(..., min_length=1, max_length=200, description="Company name.")
    catchPhrase: str = Field(
        ...,
        min_length=1,
        max_length=300,
        description="Company catch phrase.",
    )
    bs: str = Field(..., min_length=1, max_length=300, description="Business slogan.")


class UserSchema(BaseModel):
    id: int = Field(..., ge=1, le=10, description="User identifier from 1 to 10.")
    name: str = Field(..., min_length=1, max_length=100, description="Full user name.")
    username: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Public username.",
    )
    email: str = Field(
        ...,
        min_length=6,
        max_length=120,
        description="Email address string.",
    )
    address: AddressSchema = Field(..., description="Nested address object.")
    phone: str = Field(..., min_length=5, max_length=30, description="Phone number.")
    website: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Website domain/URL fragment.",
    )
    company: CompanySchema = Field(..., description="Nested company object.")

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Email is not valid.")
        return value


@pytest.mark.parametrize("user_id", range(1, 11))
def test_user_schema_validation(base_url: str, user_id: int) -> None:
    response = requests.get(f"{base_url}/{user_id}", timeout=10)

    assert response.status_code == 200

    payload = response.json()
    user = UserSchema.model_validate(payload)

    assert user.id == user_id
