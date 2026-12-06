import re
import uuid

CATEGORY_CODE_PREFIXES = {
    "aksesoris": "AKS",
    "alat tulis": "ALT",
    "elektronik": "ELE",
    "kebutuhan harian": "KEB",
    "makanan": "MAK",
    "minuman": "DRK",
}


def product_code_prefix(category_name):
    normalized_name = category_name.strip().casefold()
    if normalized_name in CATEGORY_CODE_PREFIXES:
        return CATEGORY_CODE_PREFIXES[normalized_name]
    normalized_prefix = re.sub(r"[^A-Z0-9]", "", category_name.upper())
    return (normalized_prefix + "XXX")[:3]


def next_product_code(db, prefix):
    codes = db.execute(
        "SELECT kode_produk FROM produk WHERE kode_produk LIKE ?",
        (prefix + "%",),
    ).fetchall()
    pattern = re.compile(re.escape(prefix) + r"(\d+)")
    numbers = []
    for row in codes:
        match = pattern.fullmatch(row["kode_produk"])
        if match:
            numbers.append(int(match.group(1)))
    return f"{prefix}{max(numbers, default=0) + 1:03d}"


def migrate_product_codes(connection):
    products = connection.execute(
        """SELECT p.id, k.nama_kategori, p.kode_produk
        FROM produk p
        INNER JOIN kategori k ON k.id = p.kategori_id
        ORDER BY p.id"""
    ).fetchall()
    sequences = {}
    updates = []
    for product_id, category_name, current_code in products:
        prefix = product_code_prefix(category_name)
        sequences[prefix] = sequences.get(prefix, 0) + 1
        updates.append((product_id, current_code, f"{prefix}{sequences[prefix]:03d}"))

    if all(current_code == target_code for _, current_code, target_code in updates):
        return False

    existing_codes = {current_code for _, current_code, _ in updates}
    token = uuid.uuid4().hex
    while any(f"__CODE_MIGRATION_{token}_{product_id}" in existing_codes for product_id, _, _ in updates):
        token = uuid.uuid4().hex

    for product_id, _, _ in updates:
        temporary_code = f"__CODE_MIGRATION_{token}_{product_id}"
        connection.execute(
            "UPDATE produk SET kode_produk = ? WHERE id = ?",
            (temporary_code, product_id),
        )
    for product_id, _, target_code in updates:
        connection.execute(
            "UPDATE produk SET kode_produk = ? WHERE id = ?",
            (target_code, product_id),
        )
    return True
