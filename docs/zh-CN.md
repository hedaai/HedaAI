# HedaAI 中文接入指南

[简体中文官网](https://hedaai.cn/) · [在线中文开发文档](https://hedaai.com/zh-cn/developers) · [REST 参数表](api.md) · [MCP 配置](mcp.md)

## 先查余额

在[密钥管理页](https://hedaai.cn/settings/api-keys)创建密钥，设好消费上限。把密钥保存在本地私密环境变量 `HEDAAI_API_KEY` 中。以下查询不会创建出图任务。

```bash
API=https://hedaai.cn/api/v1
curl -sS "$API/account" -H "Authorization: Bearer $HEDAAI_API_KEY"
```

返回值里的 `balance_cents` 是可用余额，`price_per_task_cents` 是默认套图价格，单位都是美分。自选张数时按实际组合计费。水印模式下成功出图也会使用余额。

## 只做一张保温杯细节图

将[请求示例](../examples/shoot.json)另存到仓库外的 `$HOME/shoot.json`，把示例网址换成你有权使用、服务端可读取的商品照片地址。示例只选主副图，取消白底首图，并指定一张细节图。确认费用后再提交。

```bash
curl -sS "$API/tasks" \
  -H "Authorization: Bearer $HEDAAI_API_KEY" \
  -H "Idempotency-Key: mug-detail-example-01" \
  -H "Content-Type: application/json" \
  --data-binary "@$HOME/shoot.json"
```

每个新订单使用不同的幂等键。遇到超时，用原键和相同请求体重试。收到 `data.task_id` 后保存它，每隔 15 至 30 秒查询一次 `GET /tasks/{task_id}`。

- `queued` 或 `processing` 表示仍在排队或生成中。
- `succeeded` 表示成功。用 `data.product_id` 请求 `GET /products/{product_id}`，读取 `images` 和 `listing_copy`。任务中的 `cost_cents` 是本次实收。
- `partial_failed` 表示部分失败，若有商品编号可取回已完成的图片。`failed` 和 `canceled` 也都是终态。这三种情况不收费。

## 通过 MCP 接入智能体

在支持自定义请求头的客户端中选择 Streamable HTTP，地址填 `https://hedaai.cn/api/v1/mcp`，使用同样的 Bearer 密钥。可参考[配置模板](../examples/mcp.json)，将其中的地址改成上面的简体中文地址。密钥只保存在客户端的私密配置里。

先调用 `get_balance`，得到用户授权后再调用 `create_product_shoot`，将幂等键放在 `idempotency_key` 参数中。每隔 30 至 60 秒调用 `get_task`，成功后调用 `get_product`。若要将结果发布到店铺，需另行取得授权。

[返回中文首页](../README.zh-CN.md) · [智能体调用流程](agents.md)
