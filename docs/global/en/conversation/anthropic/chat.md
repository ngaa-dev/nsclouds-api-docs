# Anthropic - Chat Completions

### 1. Overview

Anthropic exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `claude-fable-5`
* `claude-fable-5-large3`
* `claude-fable-5.1`
* `claude-fable-5.1-aws`
* `claude-fable-5.1-large2`
* `claude-fable-5.1-large3`
* `claude-haiku-5.5`
* `claude-haiku-5.5-aws`
* `claude-haiku-5.5-large2`
* `claude-haiku-5.5-large3`
* `claude-opus-4.8`
* `claude-opus-5-large3`
* `claude-opus-5.5`
* `claude-opus-5.5-aws`
* `claude-opus-5.5-large2`
* `claude-opus-5.5-large3`
* `claude-sonnet-5-large2`
* `claude-sonnet-5-large3`
* `claude-sonnet-5.5`
* `claude-sonnet-5.5-aws`
* `claude-sonnet-5.5-large3`


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="anthropic-en-global" path="/v1/chat/completions" method="post" %}
[OpenAPI Anthropic](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/anthropic.bundled.yaml)
{% endopenapi-operation %}
