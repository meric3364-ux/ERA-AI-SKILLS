---
name: appwrite-backend-integration
description: "Plan and test Appwrite authentication, data, storage and functions with scoped MCP access."
---

# Appwrite backend integration

1. Identify the client SDK, target project and version, account flows, data model, storage buckets and function triggers. Choose the cloud or self-hosted setup appropriate to the project.
2. Map client roles to row and file permissions. Keep server credentials in the runtime secret store. If using MCP, verify the target project and approve only the scopes required for the task.
3. Test in an isolated project with synthetic accounts. Check anonymous and cross-account denial, authorized uploads and reads, function inputs and failure handling. Exercise restore or rollback before any live cutover.

Return the resource map, permission matrix, test evidence and unresolved deployment decisions.

[Publisher documentation and source](https://github.com/appwrite/appwrite)
