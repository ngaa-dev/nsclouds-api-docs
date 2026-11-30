# OpenAI - Messages

### 1. 概述

OpenAI 在当前环境中提供的 Messages 协议能力。

{% hint style="success" %}
本接口提供与 Anthropic Messages 协议兼容的请求路径。具体行为以当前支持能力为准。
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


### 3. 接口详情

{% openapi-operation spec="openai-zh-global" path="/v1/messages" method="post" %}
[OpenAPI OpenAI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/zh/openai.bundled.yaml)
{% endopenapi-operation %}
