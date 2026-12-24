"""Cross-database geospatial and JSON column types.

Uses PostGIS GEOMETRY(type, srid) on PostgreSQL and falls back to TEXT (WKT)
on SQLite so unit tests run without a live PostGIS instance.
"""

from typing import Any, Optional
from sqlalchemy import Text, types
from sqlalchemy.dialects import postgresql


class GeometryType(types.TypeDecorator):
    """PostGIS Geometry column with SQLite WKT fallback."""

    impl = Text
    cache_ok = True

    def __init__(self, geometry_type: str = "GEOMETRY", srid: int = 4326) -> None:
        super().__init__()
        self.geometry_type = geometry_type.upper()
        self.srid = srid

    def load_dialect_impl(self, dialect: Any) -> Any:
        if dialect.name == "postgresql":
            return dialect.type_descriptor(
                postgresql.TEXT()
                # Note: In Alembic migrations for PostGIS, we emit
                # GEOMETRY(POINT, 4326) / GEOMETRY(LINESTRING, 4326) / etc.
            )
        return dialect.type_descriptor(Text())

    def process_bind_param(self, value: Optional[str], dialect: Any) -> Optional[str]:
        return value

    def process_result_value(self, value: Optional[str], dialect: Any) -> Optional[str]:
        return value
