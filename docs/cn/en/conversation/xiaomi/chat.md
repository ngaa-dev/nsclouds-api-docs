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
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="xiaomi-en-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI Xiaomi](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/xiaomi.bundled.yaml)
{% endopenapi-operation %}
