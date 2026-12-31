
# Security Design

## 1. Authentication

The application currently uses local STDIO communication.

The server is launched as a subprocess by the Python client. Access is therefore limited by the operating-system permissions of the local user.

No remote authentication mechanism is implemented.

## 2. Least Privilege

Repository analysis is restricted to the dedicated workspace directory.

The server rejects paths that resolve outside the approved directory.

Symbolic links are excluded from repository listings.

## 3. Input Validation

- Search queries must contain between 1 and 200 characters.
- Article IDs are normalized and validated.
- Repository paths are resolved before access.
- Invalid filesystem paths are rejected.

## 4. Error Handling

The server returns generic error messages for filesystem failures.

Internal logging avoids exposing unnecessary implementation details to the client.

## 5. Client Roots

The client registers a Roots callback that advertises the approved workspace.

Roots communicates the client's filesystem boundaries. Server-side path validation independently enforces the workspace restriction.

## 6. Security Limitations

- No remote authentication is implemented.
- No multi-user authorization system is implemented.
- No network transport is exposed.
- The local process operates with the permissions of its operating-system user.
```
## Client Roots

The client registers a Roots callback and shares only the approved
workspace directory.

The server can request this information through the MCP session.

The server independently validates repository paths against its
configured workspace directory.

Roots information is advisory and does not replace server-side
access control.