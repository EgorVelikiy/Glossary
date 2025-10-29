from typing import Optional
from pydantic import BaseModel, Field, ConfigDict, field_validator


class TermCreate(BaseModel):
    term: str = Field(..., description="Название термина")
    keyword: str = Field(..., description="Ключевое слово для поиска")
    description: str = Field(..., description="Описание термина")
    category: Optional[str] = Field(None, description="Категория термина")

    @field_validator("term")
    @classmethod
    def _validate_term(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Название термина не может быть пустым")
        return v

    @field_validator("keyword")
    @classmethod
    def _validate_keyword(cls, v: str) -> str:
        v = v.strip().lower()
        if not v:
            raise ValueError("Ключевое слово не может быть пустым")
        return v

    @field_validator("description")
    @classmethod
    def _validate_description(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Описание не может быть пустым")
        return v


class TermUpdate(BaseModel):
    term: Optional[str] = Field(None, description="Название термина")
    keyword: Optional[str] = Field(None, description="Ключевое слово для поиска")
    description: Optional[str] = Field(None, description="Описание термина")
    category: Optional[str] = Field(None, description="Категория термина")

    @field_validator("term")
    @classmethod
    def _validate_term(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        v = v.strip()
        if not v:
            raise ValueError("Название термина не может быть пустым")
        return v

    @field_validator("keyword")
    @classmethod
    def _validate_keyword(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        v = v.strip().lower()
        if not v:
            raise ValueError("Ключевое слово не может быть пустым")
        return v

    @field_validator("description")
    @classmethod
    def _validate_description(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        v = v.strip()
        if not v:
            raise ValueError("Описание не может быть пустым")
        return v


class TermResponse(BaseModel):
    term: str
    keyword: str
    description: str
    category: Optional[str]

    # Разрешаем формирование из ORM объектов SQLAlchemy
    model_config = ConfigDict(from_attributes=True)


