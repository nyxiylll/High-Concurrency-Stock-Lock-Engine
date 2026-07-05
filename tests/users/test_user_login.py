import pytest_asyncio
import pytest
from sqlalchemy import text
from backend.app.auth.hash import create_hash


####
# tests for nwe user
@pytest_asyncio.fixture
async def seed(get_session):
    valid_user = {
        "first_name": "daman",
        "last_name": "das",
        "email": "daman@gmail.com",
        "password": "aman",
    }
    user_data = valid_user
    query = text("""Insert into users (first_name,last_name,email,password)
                 values (:first_name,:last_name,:email,:password)""")
    await get_session.execute(
        query,
        {
            "first_name": "daman",
            "last_name": "das",
            "email": "daman@gmail.com",
            "password": create_hash("aman"),
        },
    )
    await get_session.commit()


@pytest.mark.asyncio
async def test_login_1(client, seed):

    response = await client.post(
        "/users/login",
        data={
            "username": "daman@gmail.com",
            "password": "aman",
        },
    )
    assert response.status_code == 202

    response_data = response.json()
    assert "access_token" in response_data
    assert response_data["token_type"] == "bearer"


#########
@pytest_asyncio.fixture
async def login(client,get_session,seed):

    response = await client.post(
        "/users/login",
        data={
            "username": "daman@gmail.com",
            "password": "aman",
        },
    )
    yield response.json()["access_token"]
    
############
@pytest.mark.asyncio
async def test_about(client,login):
    token = login

    response = await client.get("/users/about",
                                headers={
                                    "Authorization" : f"Bearer {token}"
                                })
    assert response.status_code == 200
    
##############
@pytest.mark.asyncio
async def test_about_1(client):
    response = await client.get("/users/about")

    assert response.status_code != 200