# DashScope - Chat Completions

### 1. 概述

DashScope 在当前环境中提供的对话生成能力。

{% hint style="success" %}
本接口提供与 OpenAI Chat Completions 兼容的请求路径。不同厂家和模型的实际参数支持范围可能不同。
{% endhint %}

**模型列表：**

* `qwen3.5-flash`
* `qwen3.5-plus`
* `qwen3.6-flash`
* `qwen3.6-max-preview`
* `qwen3.6-plus`
* `qwen3.6-plus-large2`
* `qwen3.7-max`
* `qwen3.7-plus`
* `qwen3.7-plus-large2`
* `qwen3.8-flash`
* `qwen3.8-flash-large`
* `qwen3.8-max-large2`
* `qwen3.8-max-large3`
* `qwen4-max-large`


### 2. 会话粘性说明

{% hint style="info" %}
平台为保障并发资源量，后端为多账号负载。如需提高缓存命中率，多轮对话模式可携带 HTTP 请求头 X-Session-Id，值为随机字符串，同一会话保持不变；平台会优先将请求路由到后端同一账号上。
{% endhint %}


### 3. 接口详情

{% openapi-operation spec="dashscope-zh-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI DashScope](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/zh/dashscope.bundled.yaml)
{% endopenapi-operation %}
