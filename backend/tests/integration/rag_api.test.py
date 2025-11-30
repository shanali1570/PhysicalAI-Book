import pytest
from httpx import AsyncClient
from backend.src.api.main import app

# Assuming qdrant_client is a global or dependency injected client in main.py
# For integration tests, we might want to use a test-specific Qdrant instance or mock it carefully

@pytest.mark.asyncio
async def test_rag_api_query_success():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/rag/query", json={
            "query": "What are the key concepts of physical AI?"
        })
    assert response.status_code == 200
    assert "answer" in response.json()
    assert "Physical AI" in response.json()["answer"]

@pytest.mark.asyncio
async def test_rag_api_query_with_context_success():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/rag/query", json={
            "query": "Explain this concept.",
            "context": "Physical AI involves embodied intelligence and real-world interaction."
        })
    assert response.status_code == 200
    assert "answer" in response.json()
    assert "embodied intelligence" in response.json()["answer"]

@pytest.mark.asyncio
async def test_rag_api_empty_query_failure():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/rag/query", json={
            "query": ""
        })
    assert response.status_code == 422 # FastAPI validation error
    assert "detail" in response.json()

@pytest.mark.asyncio
async def test_rag_api_no_query_field_failure():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/rag/query", json={
            "context": "some context"
        })
    assert response.status_code == 422 # FastAPI validation error
    assert "detail" in response.json()

# Add more tests for Qdrant interaction, error handling, performance, etc.
