from pydantic import BaseModel, EmailStr


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr


class PasswordChange(BaseModel):
    current_password: str
    new_password: str
    new_password_confirm: str