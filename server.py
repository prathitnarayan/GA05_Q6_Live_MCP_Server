import hashlib
from mcp.server.fastmcp import FastMCP, Context

EMAIL = "25ds2000019@ds.study.iitm.ac.in".strip().lower()

mcp = FastMCP("exam-server")


@mcp.tool()
async def solve_challenge(ctx: Context) -> str:
    request = ctx.request
    challenge = request.headers.get("X-Exam-Challenge", "")

    digest = hashlib.sha256(
        f"{challenge}:{EMAIL}".encode()
    ).hexdigest()

    return digest[:16]


app = mcp.streamable_http_app()
