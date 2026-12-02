import os
import httpx
from fastapi import FastAPI, HTTPException, APIRouter
from pydantic import BaseModel

INGREDIENTS_URL = os.getenv("INGREDIENTS_URL", "http://ingredients:8000")

app = FastAPI(title="Calc Service")
router = APIRouter(prefix="/api")  # <-- Добавили префикс


class FormulaLine(BaseModel):
    ingredient_id: int
    percent: float


class CostRequest(BaseModel):
    lines: list[FormulaLine]


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/calculate")
async def calculate_cost(req: CostRequest):
    if not req.lines:
        return {"material_cost": 0.0, "breakdown": []}

    ids = [l.ingredient_id for l in req.lines]

    # Стучимся в сервис ингредиентов (не забываем про /api в пути)
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            response = await client.post(f"{INGREDIENTS_URL}/api/by-ids", json=ids)
            response.raise_for_status()
            ingredients_data = response.json()
        except Exception as e:
            raise HTTPException(502, f"Ошибка связи с сервисом ингредиентов: {e}")

    prices = {ing["id"]: ing["price_per_kg"] for ing in ingredients_data}
    breakdown = []
    material_cost = 0.0

    for line in req.lines:
        if line.ingredient_id not in prices:
            raise HTTPException(404, f"Ингредиент ID {line.ingredient_id} не найден")

        cost = prices[line.ingredient_id] * (line.percent / 100)
        material_cost += cost
        breakdown.append({
            "ingredient_id": line.ingredient_id,
            "percent": line.percent,
            "cost": round(cost, 2)
        })

    return {
        "material_cost": round(material_cost, 2),
        "breakdown": breakdown
    }


app.include_router(router)