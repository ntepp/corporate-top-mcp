class MCPError(Exception):
    pass


class NotFoundError(MCPError):
    pass


class AuthenticationError(MCPError):
    pass
