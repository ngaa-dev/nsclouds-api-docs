# Xiaomi - Chat Completions

### 1. Overview

Xiaomi exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `mimo-v2.5`


### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="xiaomi-en-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI Xiaomi](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/xiaomi.bundled.yaml)
{% endopenapi-operation %}
