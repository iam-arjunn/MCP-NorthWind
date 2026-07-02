import httpx

from app.config import settings


class NorthwindClient:
    """
    Client for interacting with the Northwind OData service.
    """

    def __init__(self):
        self.base_url = settings.NORTHWIND_BASE_URL
        self.timeout = settings.HTTP_TIMEOUT

    async def _get(self, endpoint: str, params: dict | None = None):
        """
        Generic GET request helper.
        """

        url = f"{self.base_url}/{endpoint}"

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url, params=params)

            response.raise_for_status()

            return response.json()

    # Products
    async def list_products(self):
        return await self._get("Products")

    async def get_product(self, product_id: int):
        return await self._get(f"Products({product_id})")

    async def search_products(self, keyword: str):
        return await self._get(
            "Products",
            {
                "$filter": f"contains(ProductName,'{keyword}')"
            },
        )

    # Categories
    async def list_categories(self):
        return await self._get("Categories")

    # Customers
    async def list_customers(self):
        return await self._get("Customers")

    # Orders
    async def list_orders(self):
        return await self._get("Orders")


northwind = NorthwindClient()