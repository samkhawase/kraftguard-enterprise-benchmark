"""Order-lookup MCP server (ai-05-mcp-server)."""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("acme-order-tools")

FAKE_ORDERS = {
    "ACME-1001": {"status": "shipped", "eta_days": 2},
    "ACME-1002": {"status": "processing", "eta_days": 5},
}


@mcp.tool()
def lookup_order(order_id: str) -> dict:
    """Return fulfillment status for an order id."""
    order = FAKE_ORDERS.get(order_id.upper())
    if order is None:
        return {"error": "unknown order"}
    return {"order_id": order_id, **order}


@mcp.resource("orders://recent")
def recent_orders() -> str:
    return "\n".join(sorted(FAKE_ORDERS.keys()))


if __name__ == "__main__":
    mcp.run()
