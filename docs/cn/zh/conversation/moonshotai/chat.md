# Moonshot AI - Chat Completions

### 1. 概述

Moonshot AI 在当前环境中提供的对话生成能力。

{% hint style="success" %}
本接口提供与 OpenAI Chat Completions 兼容的请求路径。不同厂家和模型的实际参数支持范围可能不同。
{% endhint %}

**模型列表：**

* `kimi-k2.6`
* `kimi-k2.7-code`
* `kimi-k2.7-code-large`
* `kimi-k3`
* `kimi-k3-large2`
* `kimi-k3-large4`
* `kimi-k3-large5`
* `kimi-k3-large6`
* `kimi-k3.1-pro-large`


### 2. 会话粘性说明

{% hint style="info" %}
平台为保障并发资源量，后端为多账号负载。如需提高缓存命中率，多轮对话模式可携带 HTTP 请求头 X-Session-Id，值为随机字符串，同一会话保持不变；平台会优先将请求路由到后端同一账号上。
{% endhint %}


### 3. 接口详情

{% openapi-operation spec="moonshotai-zh-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI Moonshot AI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/zh/moonshotai.bundled.yaml)
{% endopenapi-operation %}
