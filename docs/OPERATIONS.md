# Operations

- Keep the service bound to localhost for local research. Add authentication and authorisation before shared deployment.
- Configure API endpoints and timeout through environment variables.
- Back up SQLite only when its contents are suitable for retention and redistribution.
- Respect upstream rate limits; avoid repeated entity-by-entity scans. Use bulk downloads for systematic analyses.
- Monitor upstream schema changes and pin an Open Targets release endpoint for reproducible studies when appropriate.
- Record query inputs, retrieval timestamps, data release identifiers, and exact source URLs in study notes.
