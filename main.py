from fastapi import FastAPI
from app.server import mcp

app = FastAPI(
    title="Northwind MCP Server"
)


@app.get("/")
async def root():
    return {
        "status": "running",
        "service": "Northwind MCP"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }


# Mount MCP endpoint
app.mount("/mcp", mcp.http_app())