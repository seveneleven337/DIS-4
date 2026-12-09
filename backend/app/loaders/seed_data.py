import csv
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Literal

from app.models import (
    Customer,
    Order,
    Product,
    Promotion,
    Return,
    SalesRepresentative,
    Store,
    Transaction,
)


StorageLocation = Literal["POSTGRESQL", "MONGODB", "BOTH"]


@dataclass(frozen=True)
class SeedRecord:
    storage_location: StorageLocation
    customer: Customer
    store: Store
    sales_representative: SalesRepresentative
    product: Product
    promotion: Promotion | None
    order: Order
    transaction: Transaction
    return_record: Return | None


def build_seed_records() -> list[SeedRecord]:
    records: list[SeedRecord] = []

    genders = ["Female", "Male", "Other"]
    segments = ["Consumer", "Corporate", "Home Office"]
    categories = ["Electronics", "Home", "Sports", "Books", "Clothing"]
    subcategories = [
        "Accessories",
        "Furniture",
        "Equipment",
        "Literature",
        "Apparel",
    ]

    for index in range(1, 31):
        customer_number = ((index - 1) % 10) + 1
        store_number = ((index - 1) % 5) + 1
        representative_number = ((index - 1) % 5) + 1
        product_number = ((index - 1) % 10) + 1

        customer = Customer(
            customer_id=f"CUST-{customer_number:03d}",
            customer_name=f"Test Customer {customer_number:03d}",
            customer_gender=genders[(customer_number - 1) % len(genders)],
            customer_segment=segments[
                (customer_number - 1) % len(segments)
            ],
        )

        store = Store(
            store_id=f"STORE-{store_number:03d}",
            store_name=f"Test Store {store_number:03d}",
            country="Finland",
            region="Uusimaa",
            city="Helsinki",
        )

        representative = SalesRepresentative(
            sales_representative_id=representative_number,
            sales_representative_name=(
                f"Test Representative {representative_number:03d}"
            ),
        )

        product = Product(
            product_id=f"PROD-{product_number:03d}",
            product_name=f"Test Product {product_number:03d}",
            product_category=categories[
                (product_number - 1) % len(categories)
            ],
            product_subcategory=subcategories[
                (product_number - 1) % len(subcategories)
            ],
        )

        promotion = None

        if index % 3 != 0:
            promotion_number = ((index - 1) % 4) + 1
            promotion = Promotion(
                promotion_code=f"PROMO-{promotion_number:03d}",
            )

        order_id = f"ORD-{index:03d}"

        order = Order(
            order_id=order_id,
            customer_id=customer.customer_id,
            store_id=store.store_id,
            sales_representative_id=representative.sales_representative_id,
            promotion_code=(
                promotion.promotion_code if promotion else None
            ),
            order_date=date(2026, 1, 1) + timedelta(days=index - 1),
            order_time=time(
                hour=9 + (index % 8),
                minute=(index * 7) % 60,
            ),
            sales_channel="Online" if index % 2 else "In-store",
            payment_method="Card" if index % 2 else "Cash",
            order_status="Completed",
            shipping_method="Standard",
            delivery_days=None if index % 7 == 0 else index % 6,
            customer_rating=(
                None
                if index % 4 == 0
                else Decimal(str((index % 5) + 1))
            ),
        )

        transaction = Transaction(
            transaction_id=f"TX-{index:03d}",
            order_id=order_id,
            product_id=product.product_id,
            customer_age=20 + (index % 40),
            quantity=1 + (index % 4),
            unit_price=Decimal(f"{20 + index}.00"),
            discount_percentage=(
                Decimal("10.00") if index % 2 == 0 else Decimal("0.00")
            ),
            sales_amount=Decimal(f"{50 + index}.00"),
            cost_amount=Decimal(f"{30 + index}.00"),
            profit=(
                None
                if index % 7 == 0
                else Decimal(f"{12 + index}.00")
            ),
            inventory_level=(
                None if index % 6 == 0 else 100 + index
            ),
        )

        return_record = None

        if index % 5 == 0:
            return_record = Return(
                order_id=order_id,
                return_reason="Test return reason",
            )

        if index <= 10:
            storage_location: StorageLocation = "POSTGRESQL"
        elif index <= 20:
            storage_location = "MONGODB"
        else:
            storage_location = "BOTH"

        records.append(
            SeedRecord(
                storage_location=storage_location,
                customer=customer,
                store=store,
                sales_representative=representative,
                product=product,
                promotion=promotion,
                order=order,
                transaction=transaction,
                return_record=return_record,
            )
        )

    return records


def _build_example_seed_records() -> list[SeedRecord]:
    records: list[SeedRecord] = []

    genders = ["Female", "Male", "Other"]
    segments = ["Consumer", "Corporate", "Home Office"]
    categories = ["Electronics", "Home", "Sports", "Books", "Clothing"]
    subcategories = [
        "Accessories",
        "Furniture",
        "Equipment",
        "Literature",
        "Apparel",
    ]

    for index in range(1, 31):
        customer_number = ((index - 1) % 10) + 1
        store_number = ((index - 1) % 5) + 1
        representative_number = ((index - 1) % 5) + 1
        product_number = ((index - 1) % 10) + 1

        customer = Customer(
            customer_id=f"CUST-{customer_number:03d}",
            customer_name=f"Test Customer {customer_number:03d}",
            customer_gender=genders[(customer_number - 1) % len(genders)],
            customer_segment=segments[
                (customer_number - 1) % len(segments)
            ],
        )

        store = Store(
            store_id=f"STORE-{store_number:03d}",
            store_name=f"Test Store {store_number:03d}",
            country="Finland",
            region="Uusimaa",
            city="Helsinki",
        )

        representative = SalesRepresentative(
            sales_representative_id=representative_number,
            sales_representative_name=(
                f"Test Representative {representative_number:03d}"
            ),
        )

        product = Product(
            product_id=f"PROD-{product_number:03d}",
            product_name=f"Test Product {product_number:03d}",
            product_category=categories[
                (product_number - 1) % len(categories)
            ],
            product_subcategory=subcategories[
                (product_number - 1) % len(subcategories)
            ],
        )

        promotion = None

        if index % 3 != 0:
            promotion_number = ((index - 1) % 4) + 1
            promotion = Promotion(
                promotion_code=f"PROMO-{promotion_number:03d}",
            )

        order_id = f"ORD-{index:03d}"

        order = Order(
            order_id=order_id,
            customer_id=customer.customer_id,
            store_id=store.store_id,
            sales_representative_id=representative.sales_representative_id,
            promotion_code=(
                promotion.promotion_code if promotion else None
            ),
            order_date=date(2026, 1, 1) + timedelta(days=index - 1),
            order_time=time(
                hour=9 + (index % 8),
                minute=(index * 7) % 60,
            ),
            sales_channel="Online" if index % 2 else "In-store",
            payment_method="Card" if index % 2 else "Cash",
            order_status="Completed",
            shipping_method="Standard",
            delivery_days=None if index % 7 == 0 else index % 6,
            customer_rating=(
                None
                if index % 4 == 0
                else Decimal(str((index % 5) + 1))
            ),
        )

        transaction = Transaction(
            transaction_id=f"TX-{index:03d}",
            order_id=order_id,
            product_id=product.product_id,
            customer_age=20 + (index % 40),
            quantity=1 + (index % 4),
            unit_price=Decimal(f"{20 + index}.00"),
            discount_percentage=(
                Decimal("10.00") if index % 2 == 0 else Decimal("0.00")
            ),
            sales_amount=Decimal(f"{50 + index}.00"),
            cost_amount=Decimal(f"{30 + index}.00"),
            profit=(
                None
                if index % 7 == 0
                else Decimal(f"{12 + index}.00")
            ),
            inventory_level=(
                None if index % 6 == 0 else 100 + index
            ),
        )

        return_record = None

        if index % 5 == 0:
            return_record = Return(
                order_id=order_id,
                return_reason="Test return reason",
            )

        if index <= 10:
            storage_location: StorageLocation = "POSTGRESQL"
        elif index <= 20:
            storage_location = "MONGODB"
        else:
            storage_location = "BOTH"

        records.append(
            SeedRecord(
                storage_location=storage_location,
                customer=customer,
                store=store,
                sales_representative=representative,
                product=product,
                promotion=promotion,
                order=order,
                transaction=transaction,
                return_record=return_record,
            )
        )

    return records


CSV_PATH = Path(__file__).resolve().parents[1] / "DataExcel" / "Sales_transactions_2022_2025.csv"


def _text(value: str | None, fallback: str) -> str:
    value = (value or "").strip()
    return value if value else fallback


def _optional_text(value: str | None) -> str | None:
    value = (value or "").strip()
    return value if value else None


def _decimal(value: str | None) -> Decimal | None:
    value = (value or "").strip()
    if not value:
        return None
    try:
        result = Decimal(value)
        return result if result.is_finite() else None
    except InvalidOperation:
        return None


def _integer(value: str | None) -> int | None:
    result = _decimal(value)
    if result is None:
        return None
    try:
        return int(result)
    except (TypeError, ValueError, OverflowError):
        return None


def build_real_seed_records() -> list[SeedRecord]:
    """Load every CSV row without modifying the source file."""
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))

    order_counts = Counter(row["Order_ID"].strip() for row in rows)
    order_occurrences: Counter[str] = Counter()
    used_order_ids: set[str] = set()
    used_transaction_ids: set[str] = set()
    representative_ids: dict[str, int] = {}

    for row in rows:
        representative_name = _text(row.get("Sales_Representative"), "Unknown Representative")
        if representative_name not in representative_ids:
            representative_ids[representative_name] = len(representative_ids) + 1

    records: list[SeedRecord] = []

    for row_number, row in enumerate(rows, start=1):
        original_order_id = _text(row.get("Order_ID"), f"AUTO-ORDER-{row_number:05d}")
        order_occurrences[original_order_id] += 1

        if order_counts[original_order_id] > 1:
            base_order_id = f"{original_order_id}-L{order_occurrences[original_order_id]:02d}"
        else:
            base_order_id = original_order_id

        order_id = base_order_id[:50]
        suffix = 2
        while order_id in used_order_ids:
            suffix_text = f"-{suffix:02d}"
            order_id = f"{base_order_id[:50-len(suffix_text)]}{suffix_text}"
            suffix += 1
        used_order_ids.add(order_id)

        original_transaction_id = _text(row.get("Transaction_ID"), "")
        if not original_transaction_id or original_transaction_id in used_transaction_ids:
            transaction_id = f"T-AUTO-{row_number:05d}"
        else:
            transaction_id = original_transaction_id
        used_transaction_ids.add(transaction_id)

        customer_id = _text(row.get("Customer_ID"), f"AUTO-CUSTOMER-{row_number:05d}")
        customer_name = _text(row.get("Customer_Name"), f"Unknown Customer {customer_id}")

        store_id = _text(row.get("Store_ID"), f"AUTO-STORE-{row_number:05d}")
        store_name = _text(row.get("Store_Name"), f"Unknown Store {store_id}")

        product_id = _text(row.get("Product_ID"), f"AUTO-PRODUCT-{row_number:05d}")
        product_name = _text(row.get("Product_Name"), f"Unknown Product {product_id}")

        representative_name = _text(row.get("Sales_Representative"), f"Unknown Representative {row_number}")
        representative_id = representative_ids.get(representative_name)
        if representative_id is None:
            representative_id = len(representative_ids) + 1
            representative_ids[representative_name] = representative_id

        promotion_code = _optional_text(row.get("Promotion_Code"))

        try:
            order_date = date.fromisoformat(_text(row.get("Order_Date"), "1970-01-01"))
        except ValueError:
            order_date = date(1970, 1, 1)

        try:
            order_time = datetime.strptime(
                _text(row.get("Order_Time"), "00:00:00"),
                "%H:%M:%S",
            ).time()
        except ValueError:
            order_time = time(0, 0, 0)

        customer_age = _integer(row.get("Customer_Age"))
        if customer_age is not None and customer_age < 0:
            customer_age = 0

        quantity = _integer(row.get("Quantity"))
        if quantity is None or quantity <= 0:
            quantity = 1

        unit_price = _decimal(row.get("Unit_Price")) or Decimal("0")
        if unit_price < 0:
            unit_price = Decimal("0")

        discount = _decimal(row.get("Discount_Percentage"))
        if discount is None or discount < 0 or discount > 100:
            discount = Decimal("0")

        sales_amount = _decimal(row.get("Sales_Amount")) or Decimal("0")
        cost_amount = _decimal(row.get("Cost_Amount")) or Decimal("0")
        profit = _decimal(row.get("Profit"))
        if sales_amount < 0:
            sales_amount = Decimal("0")
        if cost_amount < 0:
            cost_amount = Decimal("0")

        delivery_days = _integer(row.get("Delivery_Days"))
        if delivery_days is not None and delivery_days < 0:
            delivery_days = 0

        customer_rating = _decimal(row.get("Customer_Rating"))
        if customer_rating is not None and not (1 <= customer_rating <= 5):
            customer_rating = None

        inventory_level = _integer(row.get("Inventory_Level"))
        if inventory_level is not None and inventory_level < 0:
            inventory_level = 0

        if row_number <= 6015:
            storage_location: StorageLocation = "POSTGRESQL"
        elif row_number <= 12030:
            storage_location = "MONGODB"
        else:
            storage_location = "BOTH"

        return_reason = (
            _optional_text(row.get("Return_Reason"))
            if row.get("Return_Flag", "").strip().lower() in {"yes", "true", "1", "returned"}
            else None
        )

        records.append(
            SeedRecord(
                storage_location=storage_location,
                customer=Customer(
                    customer_id=customer_id,
                    customer_name=customer_name,
                    customer_gender=_optional_text(row.get("Customer_Gender")),
                    customer_segment=_optional_text(row.get("Customer_Segment")),
                ),
                store=Store(
                    store_id=store_id,
                    store_name=store_name,
                    country=_text(row.get("Country"), "Unknown"),
                    region=_optional_text(row.get("Region")),
                    city=_optional_text(row.get("City")),
                ),
                sales_representative=SalesRepresentative(
                    sales_representative_id=representative_id,
                    sales_representative_name=representative_name,
                ),
                product=Product(
                    product_id=product_id,
                    product_name=product_name,
                    product_category=_text(row.get("Product_Category"), "Unknown"),
                    product_subcategory=_optional_text(row.get("Product_Subcategory")),
                ),
                promotion=(
                    Promotion(promotion_code=promotion_code)
                    if promotion_code
                    else None
                ),
                order=Order(
                    order_id=order_id,
                    customer_id=customer_id,
                    store_id=store_id,
                    sales_representative_id=representative_id,
                    promotion_code=promotion_code,
                    order_date=order_date,
                    order_time=order_time,
                    sales_channel=_text(row.get("Sales_Channel"), "Unknown"),
                    payment_method=_text(row.get("Payment_Method"), "Unknown"),
                    order_status=_text(row.get("Order_Status"), "Unknown"),
                    shipping_method=_text(row.get("Shipping_Method"), "Unknown"),
                    delivery_days=delivery_days,
                    customer_rating=customer_rating,
                ),
                transaction=Transaction(
                    transaction_id=transaction_id,
                    order_id=order_id,
                    product_id=product_id,
                    customer_age=customer_age,
                    quantity=quantity,
                    unit_price=unit_price,
                    discount_percentage=discount,
                    sales_amount=sales_amount,
                    cost_amount=cost_amount,
                    profit=profit,
                    inventory_level=inventory_level,
                ),
                return_record=(
                    Return(order_id=order_id, return_reason=return_reason)
                    if row.get("Return_Flag", "").strip().lower() in {"yes", "true", "1", "returned"}
                    else None
                ),
            )
        )

    return records