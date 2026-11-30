# DeepSeek - Chat Completions

### 1. Overview

DeepSeek exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `deepseek-v3.2`
* `deepseek-v4-pro`
* `deepseek-v4.1-flash`
* `deepseek/deepseek-v3.2`
* `deepseek/deepseek-v4-pro`
* `deepseek/deepseek-v4.1-flash`


### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="deepseek-en-global" path="/v1/chat/completions" method="post" %}
[OpenAPI DeepSeek](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/deepseek.bundled.yaml)
{% endopenapi-operation %}
