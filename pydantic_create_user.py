from pydantic import BaseModel, EmailStr, Field, ConfigDict
from pydantic.alias_generators import to_camel


class UserSchema(BaseModel):
    """
        Базовая модель данных пользователя
    """
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    id: str
    email: EmailStr
    last_name: str
    first_name: str
    middle_name: str
    phone_number: str

class CreateUserRequestSchema(BaseModel):
    """
        Модель данных запроса на создание пользователя
    """
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    email: EmailStr
    first_name: str
    middle_name: str
    phone_number: str

class CreateUserResponseSchema(BaseModel):
    """
        Модель данных ответа на запрос создания пользователя
    """
    user: UserSchema