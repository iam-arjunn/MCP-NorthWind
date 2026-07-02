from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.server import mcp

mcp_app = mcp.http_app()

app = FastAPI(
    title="Northwind MCP Server",
    lifespan=mcp_app.lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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

app.mount("/", mcp_app)