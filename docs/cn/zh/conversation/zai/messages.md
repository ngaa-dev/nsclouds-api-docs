# Z.AI - Messages

### 1. 概述

Z.AI 在当前环境中提供的 Messages 协议能力。

{% hint style="success" %}
本接口提供与 Anthropic Messages 协议兼容的请求路径。具体行为以当前支持能力为准。
{% endhint %}

**模型列表：**

* `glm-5.1-large`
* `glm-5.3`
* `glm-5.3-flash`
* `glm-5.3-flash-large`
* `glm-5.3-flashx-large`
* `glm-5.3-large`
* `glm-5.3-large2`


### 2. 会话粘性说明

{% hint style="info" %}
平台为保障并发资源量，后端为多账号负载。如需提高缓存命中率，多轮对话模式可携带 HTTP 请求头 X-Session-Id，值为随机字符串，同一会话保持不变；平台会优先将请求路由到后端同一账号上。
{% endhint %}


### 3. 接口详情

{% openapi-operation spec="zai-zh-cn" path="/v1/messages" method="post" %}
[OpenAPI Z.AI](https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled/cn/zh/zai.bundled.yaml)
{% endopenapi-operation %}
