# Messages

### 1. Overview

Z.AI exposes Messages protocol capabilities in this environment.

{% hint style="success" %}
This endpoint provides an Anthropic Messages-compatible path. Actual behavior depends on current supported capabilities.
{% endhint %}

**Supported models：**

* `glm-5.3`
* `zai/glm-5.3`

### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}

### 3. API Details

{% openapi-operation spec="zai-en-global" path="/v1/messages" method="post" %}
[OpenAPI zai-en-global](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/zai.bundled.yaml)
{% endopenapi-operation %}
