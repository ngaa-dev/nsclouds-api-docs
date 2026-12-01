# Gemini Native

### 1. Overview

Google exposes Gemini native protocol capabilities in this environment.

{% hint style="success" %}
This endpoint provides a Google Gemini native-compatible path.
{% endhint %}

**Supported models：**

* `gemini-3.1-flash-lite-preview`
* `gemini-3.1-pro-preview`
* `google/gemini-3.1-flash-lite-preview`
* `google/gemini-3.1-pro-preview`

### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}

### 3. API Details

{% openapi-operation spec="google-en-global" path="/v1/models/{model}:generateContent" method="post" %}
[OpenAPI google-en-global](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/google.bundled.yaml)
{% endopenapi-operation %}

{% openapi-operation spec="google-en-global" path="/v1/models/{model}:streamGenerateContent" method="post" %}
[OpenAPI google-en-global](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/google.bundled.yaml)
{% endopenapi-operation %}
