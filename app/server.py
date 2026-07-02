from fastmcp import FastMCP

from app.config import settings
from app.tools import tools

# Create MCP Server
mcp = FastMCP(
    name=settings.APP_NAME,
    version=settings.APP_VERSION,
)

# Products
@mcp.tool
async def list_products():
    """
    List all Northwind products.
    """
    return await tools.list_products()


@mcp.tool
async def get_product(product_id: int):
    """
    Get a product by Product ID.
    """
    return await tools.get_product(product_id)


@mcp.tool
async def search_products(keyword: str):
    """
    Search products using a keyword.
    """
    return await tools.search_products(keyword)

# Categories
@mcp.tool
async def list_categories():
    """
    List all categories.
    """
    return await tools.list_categories()

# Customers
@mcp.tool
async def list_customers():
    """
    List all customers.
    """
    return await tools.list_customers()

# Orders
@mcp.tool
async def list_orders():
    """
    List all orders.
    """
    return await tools.list_orders()


if __name__ == "__main__":
    mcp.run()