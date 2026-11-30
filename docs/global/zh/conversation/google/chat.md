# Google - Chat Completions

### 1. 概述

Google 在当前环境中提供的对话生成能力。

{% hint style="success" %}
本接口提供与 OpenAI Chat Completions 兼容的请求路径。不同厂家和模型的实际参数支持范围可能不同。
{% endhint %}

**模型列表：**

* `gemini-3.1-flash-lite-preview`
* `gemini-3.1-pro-preview`
* `gemini-4-argon-gcp`
* `google/gemini-3.1-flash-lite-preview`
* `google/gemini-3.1-pro-preview`
* `google/gemini-4-argon-gcp`


### 2. 会话粘性说明

{% hint style="info" %}
平台为保障并发资源量，后端为多账号负载。如需提高缓存命中率，多轮对话模式可携带 HTTP 请求头 `X-Session-Id`，值为随机字符串；平台会优先将请求路由到后端同一账号上。
{% endhint %}


### 3. 接口详情

{% openapi-operation spec="google-zh-global" path="/v1/chat/completions" method="post" %}
[OpenAPI Google](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/zh/google.bundled.yaml)
{% endopenapi-operation %}
