from enum import Enum
from typing import Dict, List


class BookStatus(str, Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"


BOOKS: List[Dict] = []
