from mcp.server.fastmcp import FastMCP

from .pool import get_pool

_READ_ONLY_STARTERS = {"SELECT", "WITH", "EXPLAIN", "SHOW"}
_BLOCKED_STARTERS = {"INSERT", "UPDATE", "DELETE", "DROP", "CREATE", "ALTER", "TRUNCATE", "GRANT", "REVOKE", "COPY"}


def _assert_readonly(sql: str) -> None:
    first_word = sql.strip().split()[0].upper()
    if first_word in _BLOCKED_STARTERS:
        raise ValueError(f"Only read-only queries are allowed. Blocked: {first_word}")
    if first_word not in _READ_ONLY_STARTERS:
        raise ValueError(f"Unrecognised query start '{first_word}'. Only SELECT/WITH/EXPLAIN/SHOW allowed.")


def register_tools(mcp: FastMCP) -> None:

    @mcp.tool()
    async def execute_query(sql: str, params: list | None = None) -> list[dict]:
        """Execute a read-only SQL query (SELECT/WITH/EXPLAIN/SHOW) and return rows as list of dicts."""
        _assert_readonly(sql)
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(sql, *(params or []))
            return [dict(row) for row in rows]

    @mcp.tool()
    async def list_schemas() -> list[str]:
        """List all user-visible schemas in the database."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(
                "SELECT schema_name FROM information_schema.schemata "
                "WHERE schema_name NOT IN ('pg_catalog','information_schema','pg_toast') "
                "ORDER BY schema_name"
            )
            return [row["schema_name"] for row in rows]

    @mcp.tool()
    async def list_tables(schema: str = "public") -> list[dict]:
        """List tables in a schema with their estimated row counts."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(
                """
                SELECT t.table_name,
                       pg_class.reltuples::bigint AS estimated_rows
                FROM information_schema.tables t
                JOIN pg_class ON pg_class.relname = t.table_name
                WHERE t.table_schema = $1
                  AND t.table_type = 'BASE TABLE'
                ORDER BY t.table_name
                """,
                schema,
            )
            return [dict(row) for row in rows]

    @mcp.tool()
    async def describe_table(table: str, schema: str = "public") -> list[dict]:
        """Describe columns, data types, and nullability of a table."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(
                """
                SELECT column_name, data_type, is_nullable, column_default
                FROM information_schema.columns
                WHERE table_schema = $1 AND table_name = $2
                ORDER BY ordinal_position
                """,
                schema,
                table,
            )
            return [dict(row) for row in rows]

    @mcp.tool()
    async def sample_table(table: str, schema: str = "public", limit: int = 10) -> list[dict]:
        """Return a sample of rows from a table. Max 100 rows."""
        limit = min(limit, 100)
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(f'SELECT * FROM "{schema}"."{table}" LIMIT $1', limit)
            return [dict(row) for row in rows]

    @mcp.tool()
    async def get_table_indexes(table: str, schema: str = "public") -> list[dict]:
        """List indexes defined on a table."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            rows = await conn.fetch(
                """
                SELECT indexname, indexdef
                FROM pg_indexes
                WHERE schemaname = $1 AND tablename = $2
                ORDER BY indexname
                """,
                schema,
                table,
            )
            return [dict(row) for row in rows]
