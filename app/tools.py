from app.northwind import northwind


class NorthwindTools:
    """
    Business logic exposed through MCP tools.
    """

    @staticmethod
    async def list_products():
        """Return all products."""
        result = await northwind.list_products()
        return result.get("value", [])

    @staticmethod
    async def get_product(product_id: int):
        """Return a single product."""
        return await northwind.get_product(product_id)

    @staticmethod
    async def search_products(keyword: str):
        """Search products by name."""
        result = await northwind.search_products(keyword)
        return result.get("value", [])

    @staticmethod
    async def list_categories():
        """Return all categories."""
        result = await northwind.list_categories()
        return result.get("value", [])

    @staticmethod
    async def list_customers():
        """Return all customers."""
        result = await northwind.list_customers()
        return result.get("value", [])

    @staticmethod
    async def list_orders():
        """Return all orders."""
        result = await northwind.list_orders()
        return result.get("value", [])


tools = NorthwindTools()