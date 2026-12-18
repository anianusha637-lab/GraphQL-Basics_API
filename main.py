from fastapi import FastAPI, HTTPException
from strawberry.fastapi import GraphQLRouter
from models import Product, ProductCreate
from database import products
from graphql_schema import schema

app = FastAPI(title='Product REST and GraphQL API')

@app.get('/')
def home():
    return {'message': 'Product API is running'}

@app.get('/products')
def get_products():
    return list(products.values())

@app.get('/products/{product_id}')
def get_product(product_id: int):
    product = products.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail='Product not found')
    return product

@app.post('/products', status_code=201)
def create_product(product: ProductCreate):
    new_id = max(products.keys(), default=0) + 1
    new_product = Product(id=new_id, **product.model_dump())
    products[new_id] = new_product.model_dump()
    return products[new_id]

@app.put('/products/{product_id}')
def update_product(product_id: int, product: ProductCreate):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    updated = Product(id=product_id, **product.model_dump())
    products[product_id] = updated.model_dump()
    return products[product_id]

@app.delete('/products/{product_id}')
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    del products[product_id]
    return {'message': 'Product deleted successfully'}

app.include_router(GraphQLRouter(schema), prefix='/graphql')
