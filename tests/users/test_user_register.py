import pytest 
from tests.conftest import client ,get_session
from sqlalchemy import text
####
# tests for nwe user
@pytest.fixture
def valid_user():
    return {
            "first_name": "aman",
            "last_name": "das",
            "email": "aman@gmail.com",
            "password": "aman",
        }


@pytest.mark.asyncio
async def test_user_register_1(client,valid_user):
    response = await client.post(
        "/users/register",
        json=valid_user
    )
    assert response.status_code == 201
    assert response.json() == {"status": "User has been created Successfully"}

##
# tests for invalid user
@pytest.fixture
def invalid_user():
    return {
        "first_name": "aman",
        "last_name": "das",
        "email": "amanail.com",
        "password": "aman",
    }


@pytest.mark.asyncio
async def test_user_register_2(client, invalid_user):
    response = await client.post("/users/register", json=invalid_user)
    assert response.status_code == 422


##
#test for existing user
@pytest.mark.asyncio
async def test_user_register_3(client,valid_user,get_session):

    user_data = valid_user
    query = text("""Insert into users (first_name,last_name,email,password)
                 values (:first_name,:last_name,:email,:password)""")
    await get_session.execute(query,user_data)
    await get_session.commit()

    response = await client.post("/users/register", json=user_data)
    assert response.status_code == 409
