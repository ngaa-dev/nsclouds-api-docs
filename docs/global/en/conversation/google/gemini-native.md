# Google - Gemini Native

### 1. Overview

Google exposes Gemini native protocol capabilities in this environment.

{% hint style="success" %}
This endpoint provides a Google Gemini native-compatible path.
{% endhint %}

**Supported models：**

* `gemini-3.1-flash-lite-preview`
* `gemini-3.1-pro-preview`


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="google-en-global" path="/v1/models/{model}:generateContent" method="post" %}
[OpenAPI Google](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/google.bundled.yaml)
{% endopenapi-operation %}

{% openapi-operation spec="google-en-global" path="/v1/models/{model}:streamGenerateContent" method="post" %}
[OpenAPI Google](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/google.bundled.yaml)
{% endopenapi-operation %}
