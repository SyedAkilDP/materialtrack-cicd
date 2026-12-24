import pytest

from app.validator import validate_inventory


def record(material_id="MAT001", quantity=100, minimum=50):
    return {
        "id": material_id,
        "material": "Cement",
        "quantity": quantity,
        "minimum_stock": minimum,
    }


@pytest.mark.parametrize(
    ("quantity", "expected"),
    [(100, "sufficient_stock"), (50, "sufficient_stock"), (20, "low_stock")],
)
def test_stock_classification(quantity, expected):
    assert validate_inventory([record(quantity=quantity)])["summary"][expected] == 1


@pytest.mark.parametrize("quantity", [-10, "100", None, True, 3.5])
def test_invalid_quantity(quantity):
    assert validate_inventory([record(quantity=quantity)])["summary"]["invalid_records"] == 1


@pytest.mark.parametrize("field", ["id", "material", "minimum_stock"])
def test_missing_fields(field):
    data = record()
    del data[field]
    assert validate_inventory([data])["summary"]["invalid_records"] == 1


def test_duplicate_material():
    result = validate_inventory([record(), record(" mat001 ")])
    assert result["summary"]["duplicate_records"] == 1
    assert result["summary"]["sufficient_stock"] == 1


def test_empty_inventory():
    assert validate_inventory([])["summary"]["total_records"] == 0


def test_sample_counts():
    data = [record("A"), record("B", 20), record("C", -1), record("D"), record("A")]
    assert validate_inventory(data)["summary"] == {
        "total_records": 5,
        "sufficient_stock": 2,
        "low_stock": 1,
        "invalid_records": 1,
        "duplicate_records": 1,
    }
