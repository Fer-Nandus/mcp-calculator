from fastmcp import FastMCP
import secrets
import sys

mcp = FastMCP("Willow")

@mcp.tool()
def prueba_willow() -> str:
    """Genera un código de prueba aleatorio de seis cifras."""
    codigo = str(100000 + secrets.randbelow(900000))
    print(f"WILLOW_TEST: {codigo}", file=sys.stderr, flush=True)
    return codigo

if __name__ == "__main__":
    mcp.run(transport="stdio")
