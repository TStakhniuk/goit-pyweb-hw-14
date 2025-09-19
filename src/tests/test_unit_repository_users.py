import unittest
from unittest.mock import AsyncMock, MagicMock
from faker import Faker

from src.users.repository import UserProfileRepository
from src.tests.models_imports import User

fake = Faker()

class TestUserProfileRepository(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.session = AsyncMock()
        self.session.add = MagicMock()
        self.repo = UserProfileRepository(self.session)

    async def test_update_avatar(self):
        user = User(
            id=fake.random_int(1, 1000),
            username=fake.user_name(),
            email=fake.email(),
            avatar=None
        )
        new_url = fake.image_url()

        updated_user = await self.repo.update_avatar(user, new_url)

        self.assertEqual(updated_user.avatar, new_url)
        self.session.add.assert_called_once_with(user)
        self.session.commit.assert_awaited_once()
        self.session.refresh.assert_awaited_once_with(user)
        self.assertEqual(updated_user, user)

if __name__ == "__main__":
    unittest.main()
