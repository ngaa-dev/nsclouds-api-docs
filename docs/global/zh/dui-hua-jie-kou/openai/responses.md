# Responses

### 1. 概述

OpenAI 在当前环境中提供的 Responses 协议能力。

{% hint style="success" %}
本接口提供与 OpenAI Responses 兼容的请求路径。不同厂家和模型的实际参数支持范围可能不同。
{% endhint %}

**模型列表：**

* `gpt-5.5`
* `gpt-5.6-luna`
* `gpt-5.6-sol`
* `gpt-5.6-terra`
* `gpt-6-astra-az`
* `gpt-6-astra-large`
* `gpt-6-astra-oai`
* `gpt-6.1-sol-az`
* `gpt-6.1-sol-large`
* `gpt-6.1-sol-oai`
* `openai/gpt-5.5`
* `openai/gpt-5.6-luna`
* `openai/gpt-5.6-sol`
* `openai/gpt-5.6-terra`
* `openai/gpt-6-astra-az`
* `openai/gpt-6-astra-large`
* `openai/gpt-6-astra-oai`
* `openai/gpt-6.1-sol-az`
* `openai/gpt-6.1-sol-large`
* `openai/gpt-6.1-sol-oai`

### 2. 会话粘性说明

{% hint style="info" %}
平台为保障并发资源量，后端为多账号负载。如需提高缓存命中率，多轮对话模式可携带 HTTP 请求头 `X-Session-Id`，值为随机字符串；平台会优先将请求路由到后端同一账号上。
{% endhint %}

### 3. 文件与图片输入说明

{% hint style="info" %}
`/v1/responses` 支持通过 URL 或 data URL 传入图片和文件，也兼容 OpenAI 的 `file_id`。当前建议优先使用 `image_url`、`file_url` 或 `file_data`；图片和文件的 `file_id` 均依赖 Files API 上传、文件托管和模型侧映射能力。
{% endhint %}

| 字段          | 适用类型                         | 支持情况            | 建议                                           |
| ----------- | ---------------------------- | --------------- | -------------------------------------------- |
| `image_url` | `input_image`                | 支持              | 当前推荐，适合图片 URL 或图片 data URL                   |
| `file_url`  | `input_file`                 | 支持              | 当前推荐，适合可公开访问的文件 URL                          |
| `file_data` | `input_file`                 | 支持              | 当前推荐，适合以内联 base64 传入文件内容                     |
| `file_id`   | `input_image` / `input_file` | OpenAI 兼容字段，适配中 | 来源于 Files API 上传后返回的文件 ID，实际可用性取决于文件托管和模型侧支持 |

### 4. 接口详情

{% openapi-operation spec="openai-zh-global" path="/v1/responses" method="post" %}
[OpenAPI openai-zh-global](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/zh/openai.bundled.yaml)
{% endopenapi-operation %}
