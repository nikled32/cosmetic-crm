import os
import httpx
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# Выносим URL в константу
INGREDIENTS_URL = os.getenv("INGREDIENTS_URL", "http://ingredients:8000")

app = FastAPI(title="Calc Service")


class FormulaLine(BaseModel):
    ingredient_id: int = Field(gt=0)
    percent: float = Field(ge=0, le=100)


class CostRequest(BaseModel):
    lines: list[FormulaLine]


class CostBreakdownItem(BaseModel):
    ingredient_id: int = Field(gt=0)
    percent: float = Field(ge=0, le=100)
    cost: float


class CostResponse(BaseModel):
    material_cost: float
    breakdown: list[CostBreakdownItem]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/calculate", response_model=CostResponse)
async def calculate_cost(req: CostRequest) -> CostResponse:
    # Если список пуст, возвращаем нули (быстрый выход)
    if not req.lines:
        return CostResponse(material_cost=0.0, breakdown=[])

    # Собираем уникальные ID ингредиентов (чтобы не делать лишних запросов, если они повторяются)
    ingredient_ids = list({line.ingredient_id for line in req.lines})

    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            # Внутренний запрос напрямую по имени сервиса, без Nginx и без /api
            response = await client.post(f"{INGREDIENTS_URL}/by-ids", json=ingredient_ids)
            response.raise_for_status()
            ingredients_data = response.json()
        except httpx.RequestError as exc:
            # Более точная ошибка: сервис недоступен
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Сервис ингредиентов недоступен: {exc}"
            )
        except httpx.HTTPStatusError as exc:
            # Сервис ответил, но с ошибкой (например, 500)
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Сервис ингредиентов вернул ошибку: {exc.response.status_code}"
            )

    # Формируем словарь цен для быстрого поиска O(1)
    prices: dict[int, float] = {
        ing["id"]: float(ing["price_per_kg"])
        for ing in ingredients_data
    }

    breakdown: list[CostBreakdownItem] = []
    material_cost: float = 0.0

    for line in req.lines:
        price = prices.get(line.ingredient_id)

        if price is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Ингредиент ID {line.ingredient_id} не найден в базе"
            )

        # Считаем стоимость конкретной строки
        cost = price * (line.percent / 100.0)
        material_cost += cost

        breakdown.append(CostBreakdownItem(
            ingredient_id=line.ingredient_id,
            percent=line.percent,
            cost=round(cost, 2)
        ))

    return CostResponse(
        material_cost=round(material_cost, 2),
        breakdown=breakdown
    )