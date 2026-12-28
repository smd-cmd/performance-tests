from pydantic import BaseModel, EmailStr, Field


class UserSchema(BaseModel):
    """
        Базовая модель данных пользователя
    """
    id: str
    email: EmailStr
    last_name: str = Field(alias="lastName")
    first_name: str = Field(alias="firstName")
    middle_name: str = Field(alias="middleName")
    phone_number: str = Field(alias="phoneNumber")

class CreateUserRequestSchema(BaseModel):
    """
        Модель данных запроса на создание пользователя
    """
    email: EmailStr
    first_name: str = Field(alias="firstName")
    middle_name: str = Field(alias="middleName")
    phone_number: str = Field(alias="phoneNumber")

class CreateUserResponseSchema(BaseModel):
    """
        Модель данных ответа на запрос создания пользователя
    """
    user: UserSchema