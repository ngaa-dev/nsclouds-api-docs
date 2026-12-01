# OpenAI - Messages

### 1. Overview

OpenAI exposes Messages protocol capabilities in this environment.

{% hint style="success" %}
This endpoint provides an Anthropic Messages-compatible path. Actual behavior depends on current supported capabilities.
{% endhint %}

**Supported models：**

* `gpt-5.3-codex`
* `gpt-5.4-mini`


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header `X-Session-Id` with a random string in your request. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="openai-en-global" path="/v1/messages" method="post" %}
[OpenAPI OpenAI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/openai.bundled.yaml)
{% endopenapi-operation %}
