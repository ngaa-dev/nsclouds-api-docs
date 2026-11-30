# Moonshot AI - Chat Completions

### 1. Overview

Moonshot AI exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `kimi-k3`
* `kimi-k3-large`
* `moonshotai/kimi-k3`
* `moonshotai/kimi-k3-large`


### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="moonshotai-en-global" path="/v1/chat/completions" method="post" %}
[OpenAPI Moonshot AI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/moonshotai.bundled.yaml)
{% endopenapi-operation %}
