# MCP Server: Memory

## Purpose
Handles persistent and ephemeral memory for agents and tasks.

## Configuration
- Type: In-memory / Database
- Retention Policy: Configurable
- Integration: API endpoints for read/write

## Integration Points
- Used by agents for context recall
- Supports sequential and parallel workflows

## Example Usage
```
POST /memory/save
GET /memory/query
```
