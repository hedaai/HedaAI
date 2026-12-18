# HedaAI Product Images API

Create a gallery and listing copy from product photos. The default set includes eight gallery images and four A+ banners. Import the [OpenAPI description](openapi.json) for the five REST operations.

- **Base URL** `https://hedaai.com/api/v1`. Simplified Chinese integrations use `https://hedaai.cn/api/v1`. Both hosts serve the same authenticated API without redirecting requests.
- **Workflow** — create a task, poll or receive a webhook, then fetch the product. A task typically takes around ten minutes.
- **Cost** — check the default kit price with `GET /account`. Custom sets depend on the number of delivered images. Only successful tasks incur a charge.
- **Further reading** — [Live reference](https://hedaai.com/developers/api.md) · [MCP setup](mcp.md) · [Agent workflow](agents.md) · [中文接入指南](zh-CN.md)

## Authentication

[Create an API key](https://hedaai.com/settings/api-keys) and save the key and webhook secret separately when they are displayed. Set `HEDAAI_API_KEY` in your private environment. Send the API key as a Bearer token over HTTPS. Keep it out of source code, browser applications, screenshots and logs.

A key can have a spending cap. Once the cap is reached, creation returns `403 spend_cap_exceeded`. In `sandbox_watermarked` mode images have a watermark. **A successful task still consumes balance.**

## Response envelope

Successful responses wrap the result in `data`.

```json
{ "status": 200, "code": 200, "message": "", "data": { } }
```

Errors carry an `error_code` for programmatic matching.

```json
{ "status": 402, "code": 402, "message": "Not enough balance. Top up to continue.", "error_code": "insufficient_credits", "data": { "balance_cents": 37 } }
```

Check both the HTTP status and `data.status`. A successful poll can return HTTP 200 for a failed generation. In that case, read `data.error` for the reason.

## Quickstart

All paths below are relative to the base URL, including its `/api/v1` prefix. Run these commands from the repository root. Start with a read-only check.

```bash
API=https://hedaai.com/api/v1
curl -sS "$API/account" -H "Authorization: Bearer $HEDAAI_API_KEY"
```

[The sample request](../examples/shoot.json) selects a single detail shot. Save a copy outside the repository as `$HOME/shoot.json` and replace the example URL with a publicly reachable photo you have permission to use. Check the quantity and cost before submitting. Choose a fresh, stable identifier for each intended order.

```bash
ORDER_KEY=mug-detail-example-01
curl -sS "$API/tasks" \
  -H "Authorization: Bearer $HEDAAI_API_KEY" \
  -H "Idempotency-Key: $ORDER_KEY" \
  -H "Content-Type: application/json" \
  --data-binary "@$HOME/shoot.json"
```

Save `data.task_id` as `TASK_ID`. Repeat the first GET every 15–30 seconds while the task is queued or processing. After success, set `PRODUCT_ID` to `data.product_id` before the second GET.

```bash
curl -sS "$API/tasks/$TASK_ID" -H "Authorization: Bearer $HEDAAI_API_KEY"
curl -sS "$API/products/$PRODUCT_ID" -H "Authorization: Bearer $HEDAAI_API_KEY"
```

## Endpoints

### POST /tasks — create a generation task

Use the optional [Idempotency-Key](#idempotency) header for retries.

| Field | Type | Required | Notes |
|---|---|---|---|
| `product_name` | string | **yes** | Short product name. Strong grounding signal — be specific. |
| `images` | string[1–8] | **yes** | Product photo URLs (http/https, publicly reachable, ≤15MB each) and/or base64 / data-URIs. Multi-angle photos improve fidelity. |
| `aspect_ratio` | string | **yes** | Choose from `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `9:16`, `16:9`. Amazon main images use `1:1`. |
| `category` | string | no | Concrete category (e.g. "vacuum cleaner replacement filter"). Recommended. |
| `brand_name` | string | no | Rendered into brand-story imagery and listing copy. |
| `key_features` | string[≤10] | no | Must-show selling points. |
| `specs` | object | no | `{material, colorway, key_components[], usage_context, use_scenarios[], dimensions[], scale}`. `dimensions` are "Label: value" lines (e.g. `"Height: 24 cm"`). Recommended — the API has no interactive review step, so grounding comes from what you send. |
| `target_market` | string | no | `amazon_us` (default), `shopify`, `ebay`. `amazon_uk` / `amazon_de` / `amazon_jp` are also accepted and pin the shoot country to that market. |
| `copy_language` | string | no | Listing copy locale (`en-US`, `de-DE`, `ja-JP`, …). Default derives from `target_market`. For example, `de-DE` on Shopify selects Germany. The UK, German and Japanese Amazon markets take precedence over incompatible locales. |
| `aplus_format` | string | no | `standard` (16:9, default — also what any empty/unknown value normalizes to), `aplus_1_1`, `aplus_3_4`, `aplus_9_16`, `standard_aplus` / `premium` / `premium_mobile` / `premium_desktop` (Amazon only. `premium` delivers desktop + mobile per module, the `premium_*` variants deliver that single device). |
| `output_scope` | string | no | `full` (default), `main_only`, `aplus_only`. |
| `exclude_hero` | bool | no | Omit M1 when requesting main images. |
| `main_modules` | string[≤19] | no | Ordered secondary-image types, repetitions allowed. N entries = N secondary images, plus M1 unless excluded. Omitted or [] retains automatic planning with 8 main images (7 without M1). |
| `aplus_modules` | string[≤12] | no | Ordered A+ types, repetitions allowed. Omitted/null = four default modules. Use `[]` for no A+. `aplus_only` requires at least one module. Each module delivers one image, or two in `premium` / PC-mobile pair formats. |
| `no_human_models` | bool | no | `true` = no people in any image. |
| `supplementary_text` | string ≤5000 | no | Free-text specs/manual excerpts for the AI to read. |
| `callback_url` | string | no | Webhook for terminal status (see [Webhooks](#webhooks)). |

#### Custom image count

This request produces **four gallery images and two A+ banners**. With `exclude_hero: true`, it produces five images in total.

```json
{
  "product_name": "stainless steel insulated water bottle",
  "images": ["https://example.com/bottle.jpg"],
  "aspect_ratio": "1:1",
  "main_modules": ["core_feature", "lifestyle", "detail"],
  "aplus_modules": ["hero", "lifestyle"]
}
```

- `output_scope: "main_only"` with `exclude_hero: true` and `main_modules: ["detail"]` produces exactly one detail image.
- `output_scope: "aplus_only"` with `aplus_modules: ["lifestyle", "lifestyle"]` produces two distinct A+ images in the default format.
- `aplus_modules: []` disables A+. Omitting `main_modules` still produces the automatic main-image set. Use `aplus_only` to omit main images.
- Main types include `core_feature`, `lifestyle`, `ambient_scene`, `target_user`, `detail`, `craftsmanship`, `scale`, `dimensions`, `comparison`, `spec_table`, `ingredients`, `usage_tips`, `package`, `brand_story`, `trust`, `seasonal`, `multi_scene`, `benefit_map`, `structure`, `exploded_view`.
- A+ supports the same list plus `hero`. Unsupported/over-limit selections and conflicting scopes are rejected with `400 bad_request`. `exploded_view` requires the feature to be enabled.
- Additional formats include `aplus_4_3`, `aplus_3_2`, `aplus_2_3`, `aplus_2_44`. PC/mobile pairs such as `pair_16x9_3x4` produce two images per module (for example, 2 modules = 4 physical A+ images). The API keeps its original single-format default when `aplus_format` is omitted, including non-Amazon markets.

The response includes a task object in `data`.

```json
{
  "task_id": "3f8a…", "status": "queued", "progress": 0,
  "queue_position": 2, "eta_seconds": 840, "cost_cents": 0,
  "created_at": "2026-07-17T08:00:00Z",
  "urls": { "get": "/api/v1/tasks/3f8a…", "cancel": "/api/v1/tasks/3f8a…/cancel" }
}
```

### GET /tasks/{task_id} — poll status

A typical task moves through `queued` → `processing` and reaches one of four terminal states.

- `succeeded` — fetch the completed set using `product_id`. See `cost_cents` for the charge.
- `partial_failed` — use `product_id` to fetch available images. There is no charge.
- `failed` / `canceled` — **not charged**. `error` explains the failure.

Poll every 15–30 seconds. `queue_position`/`eta_seconds` are populated while queued.

### POST /tasks/{task_id}/cancel

Cancels a task. Free while queued. A task that already completed is unaffected (idempotent).

### GET /products/{product_id} — fetch the finished product

```json
{
  "product_id": "9c1b…", "name": "stainless steel insulated water bottle",
  "target_market": "amazon_us", "aspect_ratio": "1:1", "watermarked": false,
  "listing_copy": {
    "title": "…", "bullet_points": ["…", "…", "…", "…", "…"],
    "description": "…", "search_terms": "…",
    "meta_title": "…", "meta_description": "…", "meta_keywords": ["…"], "language": "en"
  },
  "images": [
    { "slice_id": "M1", "section": "main", "url": "https://example.com/result.jpg", "url_2k": "https://example.com/result.jpg", "width": 2048, "height": 2048, "sort_order": 1 }
  ],
  "created_at": "2026-07-17T08:11:32Z"
}
```

- `M1` is the hero (absent when excluded), `M2` onward are secondary images, up to `M20`. The A+ slice ids follow `aplus_format` (`A1–A4` for `standard`, `A1s–A4s` for `standard_aplus`, `A1d–A4d` + `A1m–A4m` for `premium`, …).
- `url_2k` appears for paid accounts after the async 2K upscale finishes (main images and eligible generic-ratio A+ images. Fixed module formats follow their own delivery size) — it may lag `succeeded` by a couple of minutes.
- Image rows appear as uploads finish. Immediately after `succeeded` a row can briefly have an empty/pending URL. Re-fetch after a few seconds if you see fewer images than the task delivers (12 by default, 16 for `premium`).
- Use the returned image URLs to display or download the images.

### GET /account — balance and key info

```json
{
  "balance_cents": 1250, "paid_balance_cents": 1000, "bonus_balance_cents": 250,
  "has_paid": true, "mode": "live", "price_per_task_cents": 100,
  "key": { "name": "prod-integration", "key_prefix": "…", "spend_cap_cents": null, "spent_cents": 700 }
}
```

## Pricing

`price_per_task_cents` gives the live price of the **default** 12-image kit. Fewer than 10 images cost $0.10 each. Sets of 10–12 cost the default kit price. Above 12, add $0.10 per additional image. For example, a six-image task costs $0.60, and a default Amazon `premium` task delivers 16 images at the default kit price + $0.40. The actual charge is task `cost_cents` (zero for failed/partially failed/canceled tasks).

## Idempotency

Pass an `Idempotency-Key` header (≤64 chars) on `POST /tasks`. Retrying with the **same key and same body** returns the original task instead of creating (and eventually charging) a duplicate. The same key with a **different body** returns `409 idempotency_conflict`.

## Webhooks

Set `callback_url` on task creation to receive a `POST` when the task reaches a terminal status. Events include `task.succeeded`, `task.partial_failed`, `task.failed`, `task.canceled`.

```json
{ "id": "evt_…", "type": "task.succeeded", "created_at": "2026-07-17T08:11:35Z", "data": { "task_id": "example-task", "status": "succeeded", "product_id": "example-product" } }
```

The example shows selected event fields. The full `data` object has the same shape as a task. Signatures follow the [Standard Webhooks](https://www.standardwebhooks.com/) spec. Read the headers `webhook-id`, `webhook-timestamp`, `webhook-signature: v1,<base64>`. Check the signature with the webhook secret, using the untouched request bytes. The signed message is the webhook ID, a period, the timestamp, another period and the raw body. Decode the secret after removing its `whsec_` prefix, compute HMAC-SHA256 and compare the Base64 digest with the supplied v1 signatures using a constant-time comparison. Reject invalid events before processing.

Respond with any 2xx quickly (do heavy work async). Delivery is attempted once immediately, then retried after **3s, 6s and 12s**. After that the webhook is marked failed (task state is still available by polling). Reject stale timestamps (>5 min) and de-duplicate by `id` for safety. `callback_url` must be a public http(s) endpoint — internal/private addresses are rejected.

## Rate limits & concurrency

| Limit | Value | On exceed |
|---|---|---|
| Requests per key | 120/min (all endpoints) | `429 rate_limited`. Check `RateLimit-Limit` / `RateLimit-Remaining` / `RateLimit-Reset` response headers |
| In-flight tasks per key | 2 (queued + processing) | `429 concurrency_limit` — wait for a task to finish |
| Platform-wide API capacity | dynamic | `429 api_capacity` — retry in a few minutes. Also returned while input images are still being fetched/decoded if capacity saturates at that stage. Nothing is charged, so a backoff retry is safe |

Generation is heavy (a variable number of AI image calls depending on the selected image count), so throughput is governed by in-flight task slots rather than request rate. Need more concurrency? Contact us.

## Errors

| `error_code` | HTTP | Meaning |
|---|---|---|
| `bad_request` | 400 | Invalid parameters. The message pinpoints the field (e.g. `images[2]: image download failed with HTTP 403`). |
| `unauthorized` | 401 | Missing/invalid API key (or the key was revoked). |
| `account_disabled` | 403 | Account banned — keys stop working. |
| `email_not_verified` / `email_bounced` | 403 | Account email must be verified/deliverable to spend. |
| `insufficient_credits` | 402 | Balance too low. `data.balance_cents` included. Top up at hedaai.com. |
| `spend_cap_exceeded` | 403 | This key's spend cap is exhausted. |
| `idempotency_conflict` | 409 | Same `Idempotency-Key`, different body. |
| `concurrency_limit` | 429 | Too many in-flight tasks on this key. |
| `api_capacity` | 429 | Platform API capacity saturated. Retry later. |
| `rate_limited` | 429 | Per-key request rate exceeded. |
| `not_found` | 404 | Task/product doesn't exist **or belongs to another account**. |
| `generation_failed` / `internal_error` | 500 | Server-side failure. Retry with the original idempotency key. |

## More examples

The [online reference](https://hedaai.com/developers/api.md) includes Python, Node.js, PHP, Java and Go examples. Use [MCP](mcp.md) to connect an AI client. Return to the [product overview](../README.md).
