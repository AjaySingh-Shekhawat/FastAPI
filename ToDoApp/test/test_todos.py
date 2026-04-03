from ..routers.todos import get_db,get_current_user
from fastapi import status
from ..models import Todos
from .utils import *



app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user


def test_read_all_authenticate(test_todo):
    response = client.get('/Todos')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{'complete':False,'title':'learn to code','description':'need to learn everyday','id':1,'priority':5,'owner_id':1}]

def test_read_one_authenticate(test_todo):
    response = client.get('/Todos/todos/1')
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {'complete':False,'title':'learn to code','description':'need to learn everyday','id':1,'priority':5,'owner_id':1}

def test_read_one_authenticate_not_found():
    response = client.get('/Todos/todos/999')
    assert response.status_code == 404
    assert response.json() == {'detail':'Todo not found'}

def test_create_todo(test_todo):
    request_data = {
        'title':'New todo!',
        'description':'New todo description',
        'priority':5,
        'complete':False
    }
    response = client.post('/Todos/todos/',json=request_data)
    assert response.status_code == 201
    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id==2).first()
    assert model.title == request_data.get('title')
    assert model.description == request_data.get('description')
    assert model.priority == request_data.get('priority')
    assert model.complete == request_data.get('complete')

def test_update_todo(test_todo):
    request_data = {
        'title':'change the title you have already',
        'description':'change the description you have ',
        'priority': 5,
        'complete':False
    }
    response = client.put('/Todos/todos/1',json=request_data)
    assert response.status_code ==  204
    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id==1).first()
    assert model.title == 'change the title you have already'

def test_update_todo_not_fount(test_todo):
    request_data = {
        'title':'change the title you have already',
        'description':'change the description you have ',
        'priority': 5,
        'complete':False
    }
    response = client.put('/Todos/todos/999',json=request_data)
    assert response.status_code ==  404
    assert response.json() == {'detail':'Todo not found'}

def test_delete_todo(test_todo):
    response = client.delete('/Todos/todos/1')
    assert response.status_code == 204
    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id==1).first()
    assert model is None

def test_delete_todo_not_found():
    response = client.delete('/Todos/todos/999')
    assert response.status_code == 404
    assert response.json() == {'detail':'Todo not found'}
