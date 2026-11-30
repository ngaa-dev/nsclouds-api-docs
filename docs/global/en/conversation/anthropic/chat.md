# Anthropic - Chat Completions

### 1. Overview

Anthropic exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `anthropic/claude-fable-5`
* `anthropic/claude-fable-5-large3`
* `anthropic/claude-fable-5.1`
* `anthropic/claude-fable-5.1-aws`
* `anthropic/claude-fable-5.1-large2`
* `anthropic/claude-fable-5.1-large3`
* `anthropic/claude-haiku-5.5`
* `anthropic/claude-haiku-5.5-aws`
* `anthropic/claude-haiku-5.5-large2`
* `anthropic/claude-haiku-5.5-large3`
* `anthropic/claude-opus-4.8`
* `anthropic/claude-opus-5-large3`
* `anthropic/claude-opus-5.5`
* `anthropic/claude-opus-5.5-aws`
* `anthropic/claude-opus-5.5-large2`
* `anthropic/claude-opus-5.5-large3`
* `anthropic/claude-sonnet-5-large2`
* `anthropic/claude-sonnet-5-large3`
* `anthropic/claude-sonnet-5.5`
* `anthropic/claude-sonnet-5.5-aws`
* `anthropic/claude-sonnet-5.5-large3`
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
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="anthropic-en-global" path="/v1/chat/completions" method="post" %}
[OpenAPI Anthropic](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/anthropic.bundled.yaml)
{% endopenapi-operation %}
