"""Helpers for inspecting the annual NYPD Stop, Question and Frisk files."""

from zipfile import BadZipFile, ZipFile

import pandas as pd
from openpyxl import load_workbook


def normalize_code(value):
    """Normalize one code value for lookup without modifying source data."""
    if value is None or pd.isna(value):
        return "<NULL>"
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def load_year_codebook(codebook_path):
    """Read field descriptions and value labels from one annual workbook."""
    workbook = load_workbook(codebook_path, read_only=True, data_only=True)
    try:
        spec_rows = list(workbook.worksheets[0].iter_rows(values_only=True))
        spec_header = next(
            i for i, row in enumerate(spec_rows)
            if row and row[0] == "Variable"
        )

        field_rows = []
        for row in spec_rows[spec_header + 1:]:
            if not row or not row[0]:
                continue
            documented_name = str(row[0]).strip()
            field_rows.append({
                "field_key": documented_name.casefold(),
                "documented_field_name": documented_name,
                "meaning": str(row[2]).strip() if row[2] is not None else "",
                "measurement_level": row[3] or "",
            })

        label_sheet = workbook["Value Labels"]
        label_rows = list(label_sheet.iter_rows(values_only=True))
        label_header = next(
            i for i, row in enumerate(label_rows)
            if row and row[0] == "Field Name"
        )

        value_rows = []
        active_field = None
        for row in label_rows[label_header + 1:]:
            field_name, encoded_value, value_label = (list(row[:3]) + [None] * 3)[:3]
            if field_name is not None and str(field_name).strip():
                active_field = str(field_name).strip()
            if active_field is not None and (encoded_value is not None or value_label is not None):
                value_rows.append({
                    "field_key": active_field.casefold(),
                    "documented_field_name": active_field,
                    "code_key": normalize_code(encoded_value) if encoded_value is not None else None,
                    "documented_code": encoded_value,
                    "codebook_value_label": (
                        str(value_label).strip() if isinstance(value_label, str) else value_label
                    ),
                })
    finally:
        workbook.close()

    return pd.DataFrame(field_rows), pd.DataFrame(value_rows)


def build_field_profile(df, field_specs):
    """Summarize each CSV field beside its matching codebook description."""
    rows = []
    for field in df.columns:
        values = df[field]
        if (pd.api.types.is_object_dtype(values.dtype)
                or pd.api.types.is_string_dtype(values.dtype)):
            blank_count = values.astype("string").str.strip().eq("").sum()
        else:
            blank_count = 0
        null_count = values.isna().sum()
        rows.append({
            "field": field,
            "field_key": str(field).casefold(),
            "inferred_dtype": str(values.dtype),
            "distinct_values": int(values.nunique(dropna=False)),
            "null_count": int(null_count),
            "blank_count": int(blank_count),
            "missing_percent": round((null_count + blank_count) / len(df) * 100, 2),
        })

    profile = pd.DataFrame(rows).merge(field_specs, on="field_key", how="left")
    profile["codebook_match_status"] = profile["documented_field_name"].notna().map(
        {True: "Matched by field name (case-insensitive)", False: "No exact name match in codebook"}
    )
    return profile[[
        "field", "meaning", "measurement_level", "codebook_match_status",
        "inferred_dtype", "distinct_values", "null_count", "blank_count", "missing_percent",
    ]]


def build_code_value_profile(df, value_specs, field_specs):
    """Count observed documented codes and attach their field-specific labels."""
    meanings = field_specs.set_index("field_key")["meaning"].to_dict()
    rows = []

    for field in df.columns:
        field_key = str(field).casefold()
        labels_for_field = value_specs.loc[value_specs["field_key"] == field_key]
        if labels_for_field.empty:
            continue

        label_lookup = {
            row["code_key"]: row["codebook_value_label"]
            for _, row in labels_for_field.iterrows()
            if row["documented_code"] is not None and row["codebook_value_label"] is not None
        }
        for raw_value, count in df[field].value_counts(dropna=False).items():
            code_key = normalize_code(raw_value)
            value_label = label_lookup.get(code_key)
            if pd.isna(raw_value):
                shown_value = "(null)"
            elif code_key == "":
                shown_value = "(blank)"
            else:
                shown_value = str(raw_value)
            rows.append({
                "field": field,
                "meaning": meanings.get(field_key, ""),
                "observed_code": shown_value,
                "codebook_label": value_label if value_label is not None else "No label listed",
                "codebook_label_found": value_label is not None,
                "count": int(count),
                "percent_within_year": round(count / len(df) * 100, 2),
            })

    return pd.DataFrame(rows)


def zip_status(path):
    """Return archive validity, member names/sizes, and any unreadable member."""
    try:
        with ZipFile(path) as archive:
            members = [
                {"name": info.filename, "uncompressed_size_bytes": info.file_size}
                for info in archive.infolist()
            ]
            corrupt_member = archive.testzip()
        return corrupt_member is None, members, corrupt_member
    except (BadZipFile, OSError):
        return False, [], "Archive is unreadable"


def is_file_prefix(shorter_path, longer_path):
    """Check whether a smaller file is an exact leading byte range of another."""
    if shorter_path.stat().st_size >= longer_path.stat().st_size:
        return False
    with shorter_path.open("rb") as shorter, longer_path.open("rb") as longer:
        while True:
            short_chunk = shorter.read(1024 * 1024)
            if not short_chunk:
                return True
            if short_chunk != longer.read(len(short_chunk)):
                return False
