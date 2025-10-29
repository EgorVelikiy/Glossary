from typing import List
from fastapi import APIRouter, HTTPException, status

from src.models import TermCreate, TermResponse, TermUpdate
from src.db import glossary_db


root_router = APIRouter(tags=["Информация"])
terms_router = APIRouter(prefix="/terms", tags=["Термины"])


@root_router.get("/")
async def root():
    return {
        "message": "Добро пожаловать в API глоссария React State Management инструментов",
        "endpoints": {
            "GET /terms": "Получить список всех терминов",
            "GET /terms/{keyword}": "Получить информацию о термине по ключевому слову",
            "POST /terms": "Добавить новый термин",
            "PUT /terms/{keyword}": "Обновить существующий термин",
            "DELETE /terms/{keyword}": "Удалить термин",
        },
    }


@terms_router.get("/", response_model=List[TermResponse])
async def get_all_terms():
    return list(glossary_db.values())


@terms_router.get("/{keyword}", response_model=TermResponse)
async def get_term_by_keyword(keyword: str):
    keyword_lower = keyword.lower()
    if keyword_lower not in glossary_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термин с ключевым словом '{keyword}' не найден",
        )
    return glossary_db[keyword_lower]


@terms_router.post("/", response_model=TermResponse, status_code=status.HTTP_201_CREATED)
async def create_term(term_data: TermCreate):
    keyword_lower = term_data.keyword.lower()
    if keyword_lower in glossary_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Термин с ключевым словом '{term_data.keyword}' уже существует",
        )
    new_term = {
        "term": term_data.term,
        "keyword": keyword_lower,
        "description": term_data.description,
        "category": term_data.category,
    }
    glossary_db[keyword_lower] = new_term
    return new_term


@terms_router.put("/{keyword}", response_model=TermResponse)
async def update_term(keyword: str, term_data: TermUpdate):
    keyword_lower = keyword.lower()
    if keyword_lower not in glossary_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термин с ключевым словом '{keyword}' не найден",
        )
    existing_term = glossary_db[keyword_lower]
    if term_data.term is not None:
        existing_term["term"] = term_data.term
    if term_data.description is not None:
        existing_term["description"] = term_data.description
    if term_data.category is not None:
        existing_term["category"] = term_data.category
    if term_data.keyword is not None and term_data.keyword.lower() != keyword_lower:
        new_keyword_lower = term_data.keyword.lower()
        if new_keyword_lower in glossary_db:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Термин с ключевым словом '{term_data.keyword}' уже существует",
            )
        existing_term["keyword"] = new_keyword_lower
        del glossary_db[keyword_lower]
        glossary_db[new_keyword_lower] = existing_term
        keyword_lower = new_keyword_lower
    return glossary_db[keyword_lower]


@terms_router.delete("/{keyword}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_term(keyword: str):
    keyword_lower = keyword.lower()
    if keyword_lower not in glossary_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термин с ключевым словом '{keyword}' не найден",
        )
    del glossary_db[keyword_lower]
    return None


