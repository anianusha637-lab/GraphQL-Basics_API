from typing import Optional
import strawberry
from database import products

@strawberry.type
class ProductType:
    id: int
    name: str
    price: float

@strawberry.type
class Query:
    @strawberry.field
    def products(self) -> list[ProductType]:
        return [ProductType(**product) for product in products.values()]

    @strawberry.field
    def product(self, id: int) -> Optional[ProductType]:
        product = products.get(id)
        return ProductType(**product) if product is not None else None

schema = strawberry.Schema(query=Query)
