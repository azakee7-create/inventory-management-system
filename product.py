from dataclasses import dataclass, asdict


@dataclass
class Product:
    product_id: str
    name: str
    category: str
    price: float
    quantity: int
    low_stock_threshold: int = 5

    def __post_init__(self):
        if not self.product_id.strip():
            raise ValueError("Product ID cannot be empty.")
        if not self.name.strip():
            raise ValueError("Product name cannot be empty.")
        if self.price < 0:
            raise ValueError("Price cannot be negative.")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        if self.low_stock_threshold < 0:
            raise ValueError("Stock threshold cannot be negative.")

    def total_value(self) -> float:
        return round(self.price * self.quantity, 2)

    def is_low_stock(self) -> bool:
        return self.quantity <= self.low_stock_threshold

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)
