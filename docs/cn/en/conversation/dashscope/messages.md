# DashScope - Messages

### 1. Overview

DashScope exposes Messages protocol capabilities in this environment.

{% hint style="success" %}
This endpoint provides an Anthropic Messages-compatible path. Actual behavior depends on current supported capabilities.
{% endhint %}

**Supported models：**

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


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="dashscope-en-cn" path="/v1/messages" method="post" %}
[OpenAPI DashScope](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/dashscope.bundled.yaml)
{% endopenapi-operation %}
