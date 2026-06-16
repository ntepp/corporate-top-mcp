import sys

import uvicorn

from .config import settings
from .server import app, mcp


def main() -> None:
    if "--http" in sys.argv:
        uvicorn.run(app, host="0.0.0.0", port=settings.confluence_server_port)
    else:
        mcp.run()


if __name__ == "__main__":
    main()
