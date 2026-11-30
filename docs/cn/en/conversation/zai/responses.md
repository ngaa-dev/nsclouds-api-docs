# Z.AI - Responses

### 1. Overview

Z.AI exposes Responses capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Responses path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `glm-4.7`


### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="zai-en-cn" path="/v1/responses" method="post" %}
[OpenAPI Z.AI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/zai.bundled.yaml)
{% endopenapi-operation %}
