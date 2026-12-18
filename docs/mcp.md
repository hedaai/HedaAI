# Connect an MCP client to HedaAI

Use a client that supports a remote [Model Context Protocol](https://modelcontextprotocol.io/) server over Streamable HTTP with a custom Authorization header. HedaAI hosts the server. No local server installation is needed.

| Setting | Value |
| --- | --- |
| Endpoint | `https://hedaai.com/api/v1/mcp` |
| Simplified Chinese endpoint | `https://hedaai.cn/api/v1/mcp` |
| Authentication | `Authorization: Bearer <HEDAAI_API_KEY>` |
| Transport | Stateless HTTP POST with JSON-RPC 2.0 |

## Connect without starting a shoot

1. [Create a key](https://hedaai.com/settings/api-keys) and set a spending cap. Select one endpoint.
2. Register it in your client's remote server settings. [This JSON template](../examples/mcp.json) illustrates the fields. Replace the placeholder through the client's private secret settings. Placeholder expansion depends on the client. Keep credentials out of shared configuration.
3. Let the client initialize and request `tools/list`. Confirm that the four tools below are available.
4. Call `get_balance` to test authentication without generating images. A client that only supports OAuth cannot use this API-key configuration.

## Tools

| Tool | Arguments | What to save |
| --- | --- | --- |
| `get_balance` | `{}` | `balance_cents`, `price_per_task_cents` for the default set and `mode` |
| `create_product_shoot` | `product_name`, `images` (1–8 public URLs), `aspect_ratio`. Supply a stable `idempotency_key` for retries. | `task_id` |
| `get_task` | `task_id` | `status`, `cost_cents` and `product_id` when available |
| `get_product` | `product_id` | `images`, `listing_copy` and `watermarked` |

The client can send this read-only message after initialization.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": { "name": "get_balance", "arguments": {} }
}
```

The next example requests a single detail shot and **can spend account balance**. Replace the URL with an authorized product photo and choose a unique key for the order. The JSON-RPC `id` pairs a request with its response. Only `idempotency_key` identifies a retry of the same shoot.

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "create_product_shoot",
    "arguments": {
      "product_name": "Stainless steel travel mug with a black lid",
      "images": ["https://example.com/mug.jpg"],
      "aspect_ratio": "1:1",
      "target_market": "amazon_us",
      "output_scope": "main_only",
      "exclude_hero": true,
      "main_modules": ["detail"],
      "idempotency_key": "mug-detail-example-01"
    }
  }
}
```

Check for a JSON-RPC `error`, then check `result.isError`. On success, parse the JSON in `result.content[0].text`. Poll `get_task` every 30–60 seconds while queued or processing. Use `get_product` after success. If you need cancellation or webhook delivery, see the [REST API](api.md).

[Agent workflow](agents.md) · [Product overview](../README.md)
