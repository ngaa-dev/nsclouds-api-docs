# Volcengine - Chat Completions

### 1. Overview

Volcengine exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `doubao-seed-2-0-pro-260215`
* `doubao-seed-2.1-pro`
* `doubao-seed-2.1-turbo`


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="volcengine-en-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI Volcengine](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/volcengine.bundled.yaml)
{% endopenapi-operation %}
