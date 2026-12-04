# 文档生成与厂家维护说明

本文档说明当前仓库的 API 文档生成方式，以及新增厂家、更新模型、验证接口时应遵循的维护流程。

## 仓库与站点同步

- 正式发布源：公司 GitHub `ngaa-dev/nsclouds-api-docs` 的 `main` 分支。
- 个人仓库仅作为备份；同步备份前先比较提交，避免覆盖双方更新。
- 国内站 `aillm.nsclouds.com` 和国际站 `aillm.nscloud.ai` 分别通过站点级 Git Sync 读取各自环境目录；迁移时将两个站点都绑定到公司仓库的 `main`，绑定完成后推送该分支自动同步页面和导航。
- GitBook 首次导入以 GitHub → GitBook 为方向；后续 GitBook 编辑也可能写回仓库，因此开始修改前先拉取远程更新。
- OpenAPI spec 的发布另走下面的同步脚本；仅调整导航无需重新导入 OpenAPI。
- 若以后切换发布仓库，需一起核对 GitBook GitHub App 授权、Git Sync 的仓库/分支/目录以及 OpenAPI raw URL，不能只改 Git remote。
- 接口验证通过环境变量传入密钥；已验证的适配限制保留在正式接口说明中，不长期维护临时测试记录。

## 当前生成链路

- 入口脚本：`build-docs.sh`
- Markdown 与导航生成：`scripts/generate_env_docs.py`
- OpenAPI YAML 生成：`scripts/render_env_openapi.rb`
- 数据源：
  - 国内：`scripts/data/cn_model_info.json`
  - 国际：`scripts/data/global_model_info.json`

构建时会生成三类产物：

- 页面文档：`docs/{cn,global}/{zh,en}/`
- GitBook 导入用 OpenAPI：`docs/{cn,global}/{zh,en}/openapi/`
- bundle 后的 OpenAPI：`docs/bundled/{cn,global}/{zh,en}/`

## 维护原则

- `docs/{cn,global}/{en,zh}/` 和 `docs/bundled/` 是生成结果，应通过脚本重建；两个环境根目录下的 `gitbook-docs.yaml` 是手工维护的站点配置。
- 左侧导航、厂家显隐、能力显隐，统一由 `scripts/data/global_model_info.json` / `scripts/data/cn_model_info.json` 决定。
- 公开能力必须按 `model_info.supported_endpoints` 判定，不按 `mode` 单独猜测。
- `model_name` 中包含 `/` 的供应商前缀别名不进入公开文档或 OpenAPI 示例；文档只展示无前缀的公开模型名。
- `Text Completions` 当前通过生成脚本开关隐藏；如需恢复，再让其跟随 `/v1/chat/completions` 展示。
- `Messages`、`Responses`、`Gemini Native`、`Embeddings` 只在 `supported_endpoints` 命中时展示。
- 国内与国际环境分别只展示各自真实公开可用的厂家与能力。

## GitBook 导航与路径约定

- 站点级 Git Sync 配置按环境存放：国际站使用 `docs/global/gitbook-docs.yaml`，Project directory 为 `./docs/global`；国内站使用 `docs/cn/gitbook-docs.yaml`，Project directory 为 `./docs/cn`。仓库根目录不放站点配置。
- 配置内的 `content.directory` 使用 `./en`、`./zh`，相对于各站点的 Project directory 解析；`path` 是站点 URL 的 Slug，不是仓库目录，不应随文件搬迁修改。
- 四个版本统一使用 `SUMMARY.md` 中的 `##` 分组标题：概况、对话接口、图像生成、图像编辑、音频转录、向量嵌入；英文使用对应英文标题。没有公开模型的能力分组不生成。
- 分组下直接列出厂家，对话厂家的接口作为子页面，不再增加可点击的分类父页面。
- 中英文采用相同英文目录：`conversation`、`image-generations`、`image-edits`、`audio-transcriptions`、`embeddings`。
- 厂家目录使用内部标识，例如 `moonshotai`、`zai`；导航显示名称仍为 Moonshot AI、Z.AI。
- 厂家页面入口使用实际存在的 `README.md`，仅环境/语言根目录使用 `SUMMARY.md` 定义导航；分组标题没有对应分类入口页。
- `docs/templates/{en,zh}/README.md` 是首页模板，`docs/templates/{en,zh}/openapi/` 是协议模板。接口 Markdown 直接由生成器创建，不再保留旧接口页面模板。
- 导航由 `scripts/generate_env_docs.py` 生成。不要在 GitBook 中另建拼音或重复英文路径；构建会清理旧的拼音目录和 `conversation-apis`。

## GitBook OpenAPI 同步

当前页面里的：

```md
{% openapi-operation spec="dashscope-en-global" path="/v1/chat/completions" method="post" %}
```

要求 GitBook 组织内已经存在对应的 OpenAPI spec slug。单纯在 Markdown 里写 raw GitHub URL，不会自动完成 GitBook 侧导入。

为避免在 GitBook 页面里逐个手工导入，可以使用：

- `scripts/sync_gitbook_openapi.py`

这个脚本会：

- 扫描 `docs/bundled/{cn,global}/{en,zh}/*.bundled.yaml`
- 自动生成 slug：`{vendor}-{lang}-{env}`
- 调 GitBook OpenAPI API 对这些 slug 执行创建或更新
- 已经在 GitBook UI 里手工导入过的 spec，只要 slug 一致，也会被直接更新

### 需要准备什么

- GitBook Developer Token
  - 环境变量：`GITBOOK_TOKEN`
- GitBook 组织 ID
  - 环境变量：`GITBOOK_ORG_ID`
  - 如果 token 只能看到一个 organization，脚本可自动选中，不必手动传

可选项：

- `GITBOOK_RAW_BASE`
  - 默认值：
    - `https://raw.githubusercontent.com/ngaa-dev/nsclouds-api-docs/main/docs/bundled`
  - 如果后续仓库地址或分支变了，可以覆盖这个值；若本机已设置此环境变量，需确认它未继续指向旧仓库

### 常用命令

先重建文档：

```bash
bash build-docs.sh
```

提交本地更新，并先推送到公司 GitHub。GitBook OpenAPI 会从公司 GitHub raw URL 拉取文件，因此同步前远端必须已有最新 `docs/bundled`。下面使用明确的公司仓库地址，避免本地 `origin` 仍指向个人仓库时推错：

```bash
git push git@github.com:ngaa-dev/nsclouds-api-docs.git main
```

公司 GitHub 推送完成后，先做 dry-run 看将要同步哪些 spec：

```bash
export GITBOOK_TOKEN=...
export GITBOOK_ORG_ID=...
python3 scripts/sync_gitbook_openapi.py --dry-run
```

正式同步全部 spec：

```bash
export GITBOOK_TOKEN=...
export GITBOOK_ORG_ID=...
python3 scripts/sync_gitbook_openapi.py --wait
```

只同步某个环境/语言/厂家：

```bash
python3 scripts/sync_gitbook_openapi.py --env global --lang en --vendor dashscope --wait
```

### 推荐维护方式

以后每次更新模型能力或 OpenAPI 模板后，按下面顺序执行：

1. 更新 `scripts/data/*.json`
2. 运行 `bash build-docs.sh`
3. 提交本地更新，并推送到公司 GitHub
4. 运行 `python3 scripts/sync_gitbook_openapi.py --dry-run`
5. 确认 dry-run URL 指向 `ngaa-dev/nsclouds-api-docs` 后，运行 `python3 scripts/sync_gitbook_openapi.py --wait`

这样就不需要再去 GitBook 页面里逐个导入 `dashscope-en-global`、`openai-zh-global` 之类的 spec。

## 更新模型或能力时怎么做

### 1. 更新数据源

先更新：

- `scripts/data/cn_model_info.json`
- `scripts/data/global_model_info.json`

重点字段：

- `model_name`
- `model_info.original_provider`
- `model_info.mode`
- `model_info.supported_endpoints`

其中：

- 厂家归属看 `original_provider`
- 页面和导航能力看 `supported_endpoints`
- 模型名包含 `/` 的供应商前缀别名会被生成器跳过

### 2. 判断是否需要改模板

以下情况通常不需要新增模板文件：

- 只是模型上下架
- 只是某个厂家新增或减少 `chat/messages/responses/images/audio/embeddings` 能力
- 新厂家复用已有兼容协议

以下情况需要改模板或脚本：

- 新增全新的协议形态
- 现有协议需要新增 path
- 某个厂家需要单独的请求/响应示例
- GitBook 展示需要补充专门的 examples 或描述

OpenAPI 生成脚本会按能力选择合适的基础模板，并自动把 examples 里的 `model` / `modelVersion` 替换成当前环境真实可用的示例模型。

图像接口优先使用厂家自己的模板；没有厂家模板时使用 `example.yaml` 中的兼容接口。OpenAI 的 `gpt-image-2` 专用参数和示例只用于 OpenAI，不能作为其他厂家的默认图像接口。可运行 `python3 scripts/test_render_env_openapi.py` 检查这一规则。

### 3. 重建文档

```bash
bash build-docs.sh
```

可按环境单独生成：

```bash
bash build-docs.sh cn
bash build-docs.sh global
```

### 4. 验证结果

至少检查以下内容：

- `docs/{env}/{lang}/SUMMARY.md` 是否符合预期导航
- `docs/{env}/{lang}/conversation/` 下厂家与能力是否正确
- `docs/{env}/{lang}/openapi/*.yaml` 是否包含正确 path、tags、examples
- `docs/bundled/{env}/{lang}/*.bundled.yaml` 是否生成成功

`build-docs.sh` 内部已执行 `swagger-cli validate`，用于校验 bundled YAML 合法性。

## 新增厂家时怎么做

### 1. 先补数据，再看生成结果

优先更新 `scripts/data/global_model_info.json` / `scripts/data/cn_model_info.json`，让生成脚本先跑出导航和页面。

如果新厂家只是兼容已有协议，通常不需要手工增加一整套 Markdown 页面，生成器会自动产出：

- 厂家目录
- README
- 能力页
- OpenAPI 文件

### 2. 什么时候需要改 `scripts/render_env_openapi.rb`

当出现以下情况时再修改：

- 新能力不属于现有 capability 集合
- 新能力需要新的 OpenAPI path
- 新协议不适合复用 `openai` / `anthropic` / `google` / 其他已有基础模板
- 需要为某个能力选择新的示例模型规则

### 3. 什么时候需要改 `scripts/generate_env_docs.py`

当出现以下情况时再修改：

- 左侧导航层级调整
- 新增能力分类
- 中英文文案需要统一变更
- 厂家 README 或能力页结构需要变化

## 接口验证建议

如果要对实际网关做验证，建议优先使用简单请求确认兼容性，再决定是否补文档示例。

常用检查项：

- `/v1/chat/completions`
- `/v1/messages`
- `/v1/responses`
- `/v1/images/generations`
- `/v1/images/edits`
- `/v1/audio/transcriptions`
- `Gemini Native` 相关路径

验证时建议记录：

- 请求命令
- 实际响应
- 是否支持流式
- 是否支持多模态
- 是否支持工具调用

这些记录如果只是临时测试，不要再放回仓库；除非它们会被明确纳入长期维护文档。

## 不再使用的旧流程

以下做法已经不适合当前仓库：

- 在 `test_openapi/` 下长期保存测试结果并作为维护入口
- 手工复制旧模板后逐个厂商维护 `docs/zh/...` 或 `docs/en/...` 页面
- 手工编辑生成后的 `docs/cn/`、`docs/global/`、`docs/bundled/` 内容

当前正确方式是：

1. 更新 `scripts/data/` 下的数据源
2. 必要时调整模板或生成脚本
3. 运行 `build-docs.sh`
4. 检查生成结果
