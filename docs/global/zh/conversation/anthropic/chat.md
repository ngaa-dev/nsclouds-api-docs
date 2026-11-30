# Anthropic - Chat Completions

### 1. 概述

Anthropic 在当前环境中提供的对话生成能力。

{% hint style="success" %}
本接口提供与 OpenAI Chat Completions 兼容的请求路径。不同厂家和模型的实际参数支持范围可能不同。
{% endhint %}

**模型列表：**

* `anthropic/claude-fable-5`
* `anthropic/claude-fable-5-large3`
* `anthropic/claude-fable-5.1`
* `anthropic/claude-fable-5.1-aws`
* `anthropic/claude-fable-5.1-large2`
* `anthropic/claude-fable-5.1-large3`
* `anthropic/claude-haiku-5.5`
* `anthropic/claude-haiku-5.5-aws`
* `anthropic/claude-haiku-5.5-large2`
* `anthropic/claude-haiku-5.5-large3`
* `anthropic/claude-opus-4.8`
* `anthropic/claude-opus-5-large3`
* `anthropic/claude-opus-5.5`
* `anthropic/claude-opus-5.5-aws`
* `anthropic/claude-opus-5.5-large2`
* `anthropic/claude-opus-5.5-large3`
* `anthropic/claude-sonnet-5-large2`
* `anthropic/claude-sonnet-5-large3`
* `anthropic/claude-sonnet-5.5`
* `anthropic/claude-sonnet-5.5-aws`
* `anthropic/claude-sonnet-5.5-large3`
* `claude-fable-5`
* `claude-fable-5-large3`
* `claude-fable-5.1`
* `claude-fable-5.1-aws`
* `claude-fable-5.1-large2`
* `claude-fable-5.1-large3`
* `claude-haiku-5.5`
* `claude-haiku-5.5-aws`
* `claude-haiku-5.5-large2`
* `claude-haiku-5.5-large3`
* `claude-opus-4.8`
* `claude-opus-5-large3`
* `claude-opus-5.5`
* `claude-opus-5.5-aws`
* `claude-opus-5.5-large2`
* `claude-opus-5.5-large3`
* `claude-sonnet-5-large2`
* `claude-sonnet-5-large3`
* `claude-sonnet-5.5`
* `claude-sonnet-5.5-aws`
* `claude-sonnet-5.5-large3`


### 2. 会话粘性说明

{% hint style="info" %}
平台为保障并发资源量，后端为多账号负载。如需提高缓存命中率，多轮对话模式可携带 HTTP 请求头 `X-Session-Id`，值为随机字符串；平台会优先将请求路由到后端同一账号上。
{% endhint %}


### 3. 接口详情

{% openapi-operation spec="anthropic-zh-global" path="/v1/chat/completions" method="post" %}
[OpenAPI Anthropic](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/zh/anthropic.bundled.yaml)
{% endopenapi-operation %}
