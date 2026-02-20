from typing import Annotated, Union

from fastapi import APIRouter, Path, Query

router = APIRouter(prefix="/path", tags=["path"])

# Path()를 통해 경로매개변수를 정의/검증할 수 있다.
@router.get("/items/{item_id}")
async def read_items(
    item_id: Annotated[int, Path(
        ..., # Elipsis (필수값을 의미)
        title="Item ID", 
        description="조회할 아이템의 고유식별자를 작성하세요.",
        example=123, # 기본값처럼 사용
        ge=1,
    )],
    q: Annotated[str | None, Query(alias="item-query")] = None,
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    return results