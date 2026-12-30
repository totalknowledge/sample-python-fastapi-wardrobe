from typing import List, Optional
from wardrobe_client import WardrobeClient
from models.user import User, UserCreate, UserUpdate
from database import get_client

USER_DRAWER = "user"


# Replace with actual hash if used in production
def hash_password(password: str) -> str:
    return "hashed_" + password


class UserService:
    def __init__(self, client: Optional[WardrobeClient] = None):
        self.client = client if client is not None else get_client()

    def create_user(self, user_data: UserCreate) -> User:
        payload = user_data.dict(exclude={"password"})
        payload["hashed_password"] = hash_password(user_data.password)
        payload["is_active"] = True
        result = self.client.upsert(payload, USER_DRAWER)
        pointer = result["Pointers"][0]
        record = self.client.read(pointer)["Record"]
        return User(**record)

    def get_all_users(self) -> List[User]:
        result = self.client.read(USER_DRAWER)
        return [User(**record) for record in result["Records"]]

    def get_user_by_id(self, user_id: str) -> Optional[User]:
        record = self.client.read(f"@{USER_DRAWER}:{user_id}")["Record"]
        if record is None:
            return None
        return User(**record)

    def update_user(self, user_id: str, user_update: UserUpdate) -> Optional[User]:
        pointer = f"@{USER_DRAWER}:{user_id}"
        existing = self.client.read(pointer)["Record"]
        if existing is None:
            return None
        updates = user_update.dict(exclude_unset=True)
        password = updates.pop("password", None)
        if password is not None:
            existing["hashed_password"] = hash_password(password)
        for field, value in updates.items():
            if value is not None:
                existing[field] = value
        self.client.upsert(existing, pointer)
        updated = self.client.read(pointer)["Record"]
        return User(**updated)

    def delete_user(self, user_id: str) -> bool:
        result = self.client.delete(f"@{USER_DRAWER}:{user_id}")
        return result["deleted"] > 0
