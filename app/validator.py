def validate_inventory(records):
    """Classify each record once; stock checks apply only to valid unique IDs."""
    seen_ids = set()
    summary = {
        "total_records": len(records),
        "sufficient_stock": 0,
        "low_stock": 0,
        "invalid_records": 0,
        "duplicate_records": 0,
    }
    results = []
    for record in records:
        material_id = record.get("id")
        material = record.get("material")
        quantity = record.get("quantity")
        minimum = record.get("minimum_stock")
        if (
            not isinstance(material_id, str)
            or not material_id.strip()
            or not isinstance(material, str)
            or not material.strip()
            or not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or not isinstance(minimum, int)
            or isinstance(minimum, bool)
            or quantity < 0
            or minimum < 0
        ):
            status = "Invalid"
            summary["invalid_records"] += 1
        elif material_id.strip().upper() in seen_ids:
            status = "Duplicate"
            summary["duplicate_records"] += 1
        else:
            seen_ids.add(material_id.strip().upper())
            if quantity < minimum:
                status = "Low Stock"
                summary["low_stock"] += 1
            else:
                status = "Sufficient Stock"
                summary["sufficient_stock"] += 1
        results.append({**record, "status": status})
    return {"summary": summary, "results": results}
