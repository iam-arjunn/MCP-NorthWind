import asyncio

from app.northwind import northwind


async def main():
    products = await northwind.list_products()
    print(products)


asyncio.run(main())