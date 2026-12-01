# Chat Completions

### 1. Overview

OpenAI exposes conversation capabilities in this environment.

{% hint style="success" %}
This endpoint provides an OpenAI-compatible Chat Completions path. Actual parameter support may vary by vendor and model.
{% endhint %}

**Supported models：**

* `gpt-5.5`
* `gpt-5.6-luna`
* `gpt-5.6-sol`
* `gpt-5.6-terra`
* `gpt-6-astra-az`
* `gpt-6-astra-large`
* `gpt-6-astra-oai`
* `gpt-6.1-sol-az`
* `gpt-6.1-sol-large`
* `gpt-6.1-sol-oai`
* `openai/gpt-5.5`
* `openai/gpt-5.6-luna`
* `openai/gpt-5.6-sol`
* `openai/gpt-5.6-terra`
* `openai/gpt-6-astra-az`
* `openai/gpt-6-astra-large`
* `openai/gpt-6-astra-oai`
* `openai/gpt-6.1-sol-az`
* `openai/gpt-6.1-sol-large`
* `openai/gpt-6.1-sol-oai`

### 2. Session Stickiness

{% hint style="info" %}
To protect concurrent capacity, the platform load-balances across multiple backend accounts. To improve cache hit rates in multi-turn conversations, include an `X-Session-Id` HTTP header with a random string; the platform will preferentially route requests to the same backend account.
{% endhint %}

### 3. File Input Notes

{% hint style="info" %}
`/v1/chat/completions` supports base64 file input through `file_data` and keeps OpenAI-compatible `file_id`; it does not support `file_url`. Use the Responses API when you need to pass files by URL.
{% endhint %}

| Field       | Support                                | Recommendation                                                                                    |
| ----------- | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `file_data` | Supported                              | Recommended today for inline base64 file content                                                  |
| `file_id`   | OpenAI-compatible field, in adaptation | Comes from a Files API upload; actual availability depends on file hosting and model-side support |
| `file_url`  | Not supported                          | Use `/v1/responses` with `input_file.file_url` instead                                            |

### 4. API Details

{% openapi-operation spec="openai-en-global" path="/v1/chat/completions" method="post" %}
[OpenAPI openai-en-global](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/global/en/openai.bundled.yaml)
{% endopenapi-operation %}
