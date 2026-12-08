# Z.AI - Chat Completions

### 1. Overview

Z.AI exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `glm-4.6`
* `glm-4.6v`
* `glm-4.7`
* `glm-5`
* `glm-5.1`
* `glm-5.1-large`
* `glm-5.2`
* `glm-5.3`
* `glm-5.3-flash`
* `glm-5.3-flash-large`
* `glm-5.3-flashx-large`
* `glm-5.3-large`
* `glm-5.3-large2`


### 2. Session Stickiness

{% hint style="info" %}
To ensure concurrent resource availability, the backend uses multi-account load balancing. To improve cache hit rates in multi-turn conversation mode, include the HTTP request header X-Session-Id with a random string in your request, keeping it unchanged within the same session. The platform will preferentially route requests to the same backend account.
{% endhint %}


### 3. API Details

{% openapi-operation spec="zai-en-cn" path="/v1/chat/completions" method="post" %}
[OpenAPI Z.AI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/en/zai.bundled.yaml)
{% endopenapi-operation %}
