import os
from typing import Optional

# Placeholder for Better-Auth.com SDK/API integration
BETTER_AUTH_API_KEY = os.environ.get("BETTER_AUTH_API_KEY")

if not BETTER_AUTH_API_KEY:
    # In a real application, you'd handle this more gracefully, e.g., via configuration
    print("WARNING: BETTER_AUTH_API_KEY not set. Authentication features will be non-functional.")

async def authenticate_user(username: str, password: str) -> Optional[dict]:
    """Simulates user authentication via Better-Auth.com."""
    print(f"Attempting to authenticate user: {username}")
    # In a real scenario, this would involve calling the Better-Auth.com API
    if username == "test@example.com" and password == "password123":
        return {"user_id": 1, "email": "test@example.com", "is_active": True}
    return None

async def register_user(email: str, password: str, software_background: str, hardware_background: str, preferred_language: str) -> Optional[dict]:
    """Simulates user registration via Better-Auth.com with custom fields."""
    print(f"Attempting to register user: {email}")
    # In a real scenario, this would involve calling the Better-Auth.com API
    # and potentially storing custom fields in Neon (handled by US3 implementation)
    if "@" in email and len(password) > 5:
        return {"user_id": 2, "email": email, "is_active": True, "software_background": software_background, "hardware_background": hardware_background, "preferred_language": preferred_language}
    return None