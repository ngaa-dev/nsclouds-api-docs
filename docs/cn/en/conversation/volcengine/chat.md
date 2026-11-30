# Volcengine - Chat Completions

### 1. Overview

Volcengine exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `doubao-seed-2-0-lite-260215`
* `doubao-seed-2-0-pro-260215`


### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="volcengine-en-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI Volcengine](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/volcengine.bundled.yaml)
{% endopenapi-operation %}
