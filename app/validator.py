def compare_payloads(legacy_payload: dict, transformed_payload: dict) -> list[str]:
    issues: list[str] = []

    field_mapping = {
        "invoice_id": "id",
        "customer": "client_name",
        "invoice_date": "date",
        "currency": "currency",
        "total_amount": "amount_due",
    }

    for legacy_field, transformed_field in field_mapping.items():
        if legacy_field not in legacy_payload:
            issues.append(f"Missing legacy field '{legacy_field}'")
            continue
        if transformed_field not in transformed_payload:
            issues.append(f"Missing transformed field '{transformed_field}'")
            continue
        if legacy_payload[legacy_field] != transformed_payload[transformed_field]:
            issues.append(
                f"Value mismatch for '{legacy_field}' -> '{transformed_field}'"
            )

    legacy_items = legacy_payload.get("items", [])
    transformed_items = transformed_payload.get("line_items", [])
    if len(legacy_items) != len(transformed_items):
        issues.append("Line item count mismatch")
        return issues

    line_item_mapping = {
        "description": "name",
        "quantity": "qty",
        "unit_price": "price",
    }
    for index, legacy_item in enumerate(legacy_items):
        transformed_item = transformed_items[index]
        for legacy_field, transformed_field in line_item_mapping.items():
            if legacy_field not in legacy_item:
                issues.append(
                    f"Missing legacy line-item field '{legacy_field}' at index {index}"
                )
                continue
            if transformed_field not in transformed_item:
                issues.append(
                    f"Missing transformed line-item field '{transformed_field}' at index {index}"
                )
                continue
            if legacy_item[legacy_field] != transformed_item[transformed_field]:
                issues.append(
                    f"Line-item mismatch for '{legacy_field}' -> '{transformed_field}' at index {index}"
                )

    return issues
