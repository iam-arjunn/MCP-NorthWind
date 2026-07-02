from dataclasses import dataclass


@dataclass
class Settings:
    # Northwind OData V4 Service
    NORTHWIND_BASE_URL: str = (
        "https://services.odata.org/V4/Northwind/Northwind.svc"
    )

    # HTTP timeout (seconds)
    HTTP_TIMEOUT: int = 30

    # App Info
    APP_NAME: str = "Northwind MCP Server"
    APP_VERSION: str = "1.0.0"


settings = Settings()