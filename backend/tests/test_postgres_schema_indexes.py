import io
import re

SCHEMA_PATH = r"F:\nilekey\nile-key-project\nile-key22\.kilo\plans\nile-key-neon-migration\POSTGRES_SCHEMA.sql"


def test_schema_total_indexes_are_64():
    with io.open(SCHEMA_PATH, encoding="utf-8") as f:
        text = f.read()

    # تعريفات الفهارس الصريحة: CREATE INDEX و CREATE UNIQUE INDEX
    explicit_indexes = re.findall(
        r"(?im)^\s*CREATE\s+(?:UNIQUE\s+)?INDEX", text
    )

    # قيود PRIMARY KEY على مستوى العمود أو الجدول
    primary_keys = re.findall(r"\bPRIMARY\s+KEY\b", text)

    # تعريفات الجداول CREATE TABLE
    tables = re.findall(r"(?im)^\s*CREATE\s+TABLE", text)

    explicit_count = len(explicit_indexes)
    pk_count = len(primary_keys)
    table_count = len(tables)
    total_expected = explicit_count + pk_count

    # توضيح التصميم:
    # الفهارس الصريحة (24) تُعرّف صراحةً في schéma عبر CREATE INDEX / CREATE UNIQUE INDEX.
    # فهارس Primary Key (40) يُنشئها PostgreSQL تلقائيًا عند وجود قيد PRIMARY KEY على العمود أو الجدول.
    # الإجمالي المتوقع = 24 صريح + 40 PK تلقائي = 64 فهرس.
    assert table_count == 40, (
        "عدد الجداول هو %d، المتوقع 40" % table_count
    )
    assert explicit_count == 24, (
        "عدد الفهارس الصريحة هو %d، المتوقع 24" % explicit_count
    )
    assert pk_count == 40, (
        "عدد قيود Primary Key هو %d، المتوقع 40" % pk_count
    )
    assert total_expected == 64, (
        "إجمالي الفهارس المتوقع هو %d (24 صريح + 40 PK تلقائي)، المتوقع 64" % total_expected
    )
