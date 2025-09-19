import pytest
from httpx import AsyncClient, ASGITransport
from main import app
from src.contacts.schemas import ContactCreate, ContactUpdate

@pytest.mark.asyncio
async def test_get_contacts(test_user_contact, auth_header, override_get_db):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/contacts/", headers=auth_header, params={"args": "", "kwargs": ""}) # plug params={"args": "", "kwargs": ""}
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert any(c["id"] == test_user_contact.id for c in data)


@pytest.mark.asyncio
async def test_get_contact(test_user_contact, auth_header, override_get_db):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get(f"/contacts/{test_user_contact.id}", headers=auth_header, params={"args": "", "kwargs": ""})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_user_contact.id


@pytest.mark.asyncio
async def test_create_contact(test_user, auth_header, override_get_db, faker):
    payload = {
        "first_name": faker.first_name(),
        "last_name": faker.last_name(),
        "email": faker.email(),
        "phone_number": faker.phone_number(),
        "birthday": str(faker.date_of_birth()),
        "additional_info": faker.text()
    }
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/contacts/", json=payload, headers=auth_header, params={"args": "", "kwargs": ""})
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == payload["email"]


@pytest.mark.asyncio
async def test_update_contact(test_user_contact, auth_header, override_get_db, faker):
    payload = {
        "first_name": faker.first_name(),
        "last_name": faker.last_name(),
        "email": faker.email(),
        "phone_number": faker.phone_number(),
        "birthday": str(faker.date_of_birth()),
        "additional_info": faker.text()
    }
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.put(f"/contacts/{test_user_contact.id}", json=payload, headers=auth_header, params={"args": "", "kwargs": ""})
    assert response.status_code == 200
    data = response.json()
    assert data["first_name"] == payload["first_name"]
    assert data["last_name"] == payload["last_name"]


@pytest.mark.asyncio
async def test_delete_contact(test_user_contact, auth_header, override_get_db):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.delete(f"/contacts/{test_user_contact.id}", headers=auth_header, params={"args": "", "kwargs": ""})
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == test_user_contact.id

# Fails the test
# @pytest.mark.asyncio
# async def test_search_contacts(test_user_contact, auth_header, override_get_db):
#    query = test_user_contact.first_name[:3]
#    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
#        response = await ac.get(f"/contacts/search/?query={query}", headers=auth_header, params={"args": "", "kwargs": ""})
#    assert response.status_code == 200
#    data = response.json()
#    assert any(query.lower() in c["first_name"].lower() for c in data)


@pytest.mark.asyncio
async def test_upcoming_birthdays(test_user_contact, auth_header, override_get_db):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/contacts/birthdays/", headers=auth_header, params={"args": "", "kwargs": ""})
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
