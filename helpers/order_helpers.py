import random
import string
from datetime import datetime
from typing import List, Optional

class Order:
    def __init__(
        self,
        ingredients: List[str],
        order_id: Optional[str] = None,
        status: str = "created",
        number: Optional[int] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None,
    ):
        self.ingredients = ingredients
        self.id = order_id
        self.status = status
        self.number = number
        self.created_at = created_at
        self.updated_at = updated_at

    def is_done(self) -> bool:
        return self.status == "done"

    def has_ingredients(self) -> bool:
        return len(self.ingredients) > 0

    def ingredient_count(self) -> int:
        return len(self.ingredients)

    def to_json(self) -> dict:
        return {
            "ingredients": self.ingredients,
            "_id": self.id,
            "status": self.status,
            "number": self.number,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
        }

    @classmethod
    def random(cls, ingredient_count: int = 3) -> "Order":
        now = datetime.utcnow().isoformat() + "Z"

        ingredients = ["61c0c5a71d1f82001bdaaa6c"]

        return cls(
            ingredients=ingredients,
            order_id=cls._random_id(),
            status=random.choice(["created", "pending", "done"]),
            number=random.randint(1, 10_000),
            created_at=now,
            updated_at=now,
        )

    @staticmethod
    def _random_ingredient_id() -> str:
        return "".join(random.choices("abcdef0123456789", k=24))

    @staticmethod
    def _random_id() -> str:
        return "".join(random.choices(string.ascii_lowercase + string.digits, k=24))
