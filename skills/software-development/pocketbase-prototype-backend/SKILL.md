---
name: pocketbase-prototype-backend
description: "Build a PocketBase prototype with SQLite-backed collections, account rules and a restore test."
---

# PocketBase prototype backend

1. Select a release from the current upstream and read its upgrade notes. Use a separate data directory and version-control schema migrations.
2. Define collections and API rules for guests, owners and administrators. Exercise read, write and realtime permissions using separate synthetic accounts.
3. Back up fixture data and restore into a fresh instance. Apply the intended migration to the restored copy and confirm the same permissions and record counts.

Return the pinned release, migrations, API rule matrix and backup/restore evidence.

[Publisher documentation and source](https://ganigeorgiev.com/pocketbase/pocketbase)
