from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_rest_get_products():
    response = client.get('/products')
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_rest_get_product():
    response = client.get('/products/1')
    assert response.status_code == 200
    assert response.json()['name'] == 'Laptop'

def test_graphql_get_products():
    response = client.post('/graphql', json={'query': '{ products { id name price } }'})
    assert response.status_code == 200
    assert 'errors' not in response.json()
    assert len(response.json()['data']['products']) > 0

def test_graphql_get_single_product():
    response = client.post('/graphql', json={'query': '{ product(id: 1) { id name } }'})
    assert response.status_code == 200
    assert 'errors' not in response.json()
    assert response.json()['data']['product']['name'] == 'Laptop'

def test_rest_and_graphql_integration():
    created = client.post('/products', json={'name': 'Test Monitor', 'price': 10000})
    assert created.status_code == 201
    product_id = created.json()['id']
    query = 'query GetProduct($id: Int!) { product(id: $id) { id name price } }'
    response = client.post('/graphql', json={'query': query, 'variables': {'id': product_id}})
    assert response.status_code == 200
    assert 'errors' not in response.json()
    assert response.json()['data']['product']['name'] == 'Test Monitor'
