# Moonshot AI - Messages

### 1. Overview

Moonshot AI exposes Messages protocol capabilities in this environment.

{% hint style="success" %}
This endpoint provides an Anthropic Messages-compatible path. Actual behavior depends on current supported capabilities.
{% endhint %}

**Supported models：**

* `kimi-k2.6`
* `kimi-k2.7-code`
* `kimi-k3`
* `kimi-k3-large2`
* `kimi-k3-large4`
* `kimi-k3-large5`
* `kimi-k3-large6`
* `kimi-k3.1-pro-large`


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="moonshotai-en-cn" path="/v1/messages" method="post" %}
[OpenAPI Moonshot AI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/moonshotai.bundled.yaml)
{% endopenapi-operation %}
