# main.py
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
from pydantic import BaseModel

# Create your FastAPI app
app = FastAPI(
    title="My FastAPI MCP Server",
    description="A simple API exposing various operations as MCP tools"
)

# Define a Pydantic model for an example endpoint
class Item(BaseModel):
    name: str
    price: float

# Add a regular FastAPI endpoint
@app.get("/items/{item_id}", response_model=Item, operation_id="get_item_details")
async def read_item(item_id: str):
    """
    Retrieve details for a specific item by its ID.
    This description will be used by the MCP client.
    """
    return {"name": "Example Item", "price": 12.34}

@app.post("/items/", operation_id="create_new_item")
async def create_item(item: Item):
    """
    Create a new item with a name and price.
    """
    return {"message": f"Item '{item.name}' created"}

# Create an MCP server instance based on the FastAPI app
mcp = FastApiMCP(
    app,
    name="Item Management MCP",
    description="Tools for managing items in the database"
)

# Mount the MCP server directly to your FastAPI app at the '/mcp' path
mcp.mount()

if __name__ == "__main__":
    import uvicorn
    # Run the combined application
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
