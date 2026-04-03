from .utils import *
from ..routers.users import get_db, get_current_user
from fastapi import status

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response=client.get('/user')
    assert response.status_code == status.HTTP_200_OK
    assert response.json()['username']=='ajaytest'
    assert response.json()['email']=='ajay@gmail.com'
    assert response.json()['first_name']=='ajay'
    assert response.json()['last_name']=='singh'
    assert response.json()['role']=='admin'
    assert response.json()['phone_number']=='9549830688'

def test_change_password(test_user):
    response=client.put('/user/password',json={'password':'shekhawat','new_password':'newajaytest'})
    assert response.status_code == status.HTTP_204_NO_CONTENT

def test_change_password_invalid_current_password(test_user):
    response = client.put('/user/password', json={'password': 'wrongpassword', 'new_password': 'shekhawat'})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {'detail':'Error on password change'}

def test_change_phone_number_success(test_user):
    response=client.put('/user/PhoneNumber/1234567890')
    assert response.status_code == status.HTTP_204_NO_CONTENT