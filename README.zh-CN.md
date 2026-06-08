# Mermaid Visualizer

Mermaid Visualizer 是一个平台无关的 skill，用于把任务、需求、Bug 分析、实现计划、业务流程、事故复盘、架构说明、数据模型和优先级排序问题转换成合适的 Mermaid 图。

它的重点不是“总是画流程图”，而是根据场景选择更合适的图：交互用时序图，状态用状态图，计划用甘特图，数据关系用 ER 图，优先级用象限图。

[English README](README.md)

## 触发条件

当用户提出以下需求时，应触发该 skill：

- 绘制、可视化、梳理、映射某个任务、流程、需求、Bug、事故或架构说明。
- 把一段解释转换成 Mermaid 图。
- 让助手选择合适的图类型。
- 将 Bug 分析、故障复盘、根因分析用图展示。
- 拆解需求、验收标准、实现步骤、用户旅程或决策逻辑。
- 解释 API 调用、异步事件、状态流转或数据关系。
- 将 Mermaid 可视化结果保存成 Markdown 或 HTML 文档。
- 明确要求输出到 `docs/` 或其他文档目录。

典型触发语句：

- “把这个 Bug 分析画成合适的 Mermaid 图。”
- “可视化这些需求。”
- “画一下 API 调用链。”
- “把这些状态流转画出来。”
- “用象限图排一下这些需求优先级。”
- “输出一个可查看的图到 docs 目录。”

## 触发后会做什么

触发后，该 skill 会：

1. 判断场景类型：Bug/RCA、需求、实现计划、架构、交互流程、状态生命周期、事故时间线、排期、数据模型、用户旅程或优先级排序。
2. 根据“信息形状”选择 Mermaid 图类型。
3. 判断当前输出界面是否能渲染 Mermaid。
4. 如果能渲染，直接输出 Mermaid fenced code block。
5. 如果只是普通控制台，则默认不打印原始 Mermaid，而是生成文件并告诉用户路径。
6. 如果用户要求保存文件，则生成 Markdown；如果需要浏览器查看渲染图，则同时生成 HTML。

默认情况下，图或可打开的图文件是主要输出，文字说明只作为辅助。

## 场景与图类型

| 场景 | 推荐图 |
| --- | --- |
| Bug / 根因分析 | `flowchart TD`；如果核心是服务调用顺序或并发竞争，用 `sequenceDiagram` |
| 需求与范围拆解 | `mindmap`；如果要表达验收流程，用 `flowchart TD` |
| 实现计划 | `flowchart TD`；如果有日期或并行工作流，用 `gantt` |
| API / 服务交互 | `sequenceDiagram` |
| 组件拓扑 | `flowchart LR` |
| 状态生命周期 | `stateDiagram-v2` |
| 事故时间线 | `timeline`；如果要解释原因，再补 RCA `flowchart TD` |
| 数据 / 领域模型 | `erDiagram` |
| 用户体验流程 | `journey` |
| 优先级排序 | `quadrantChart` |
| 简单数值占比 | `pie` |

更完整的模板在 [references/visual-patterns.md](references/visual-patterns.md)。

## 输出在哪里

支持 Mermaid 渲染的界面：

- 直接输出 Mermaid fenced code block，例如 GitHub、Markdown Preview、支持 Mermaid 的聊天界面。

普通控制台：

- 不默认打印原始 Mermaid 符号。
- 生成文件后，只告诉用户路径。
- 推荐同时生成：
  - `docs/<slug>.md`：适合提交到仓库文档。
  - `docs/<slug>.html`：适合用浏览器直接查看渲染后的图。

HTML 文件会通过 CDN 加载 Mermaid 渲染器，因此打开 HTML 时需要能访问 CDN。

## 辅助脚本

包内提供一个脚本，用于把 Mermaid 内容写成 Markdown 和 HTML：

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --body body.md --format both
```

也可以直接传入正文：

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --format both --body-text '```mermaid
flowchart TD
  symptom["现象"] --> cause["原因"]
  cause --> fix["修复"]
```'
```

默认输出：

```text
docs/bug-analysis.md
docs/bug-analysis.html
```

只输出 Markdown：

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --body body.md --format md
```

只输出 HTML：

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --body body.md --format html
```

自定义输出目录：

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --output-dir architecture --body body.md --format both
```

输出到：

```text
architecture/bug-analysis.md
architecture/bug-analysis.html
```

## Demo

用户输入：

```text
把这个 Bug 可视化：登录偶发失败。前端在 token refresh 之后收到 401。日志显示两个 refresh 请求并发执行，较旧的 refresh 响应覆盖了较新的 token。需要串行化 refresh 调用，忽略过期响应，并测试并发请求。
```

因为这个问题的核心是前端和认证服务之间的并发 refresh 顺序，所以应优先选择 `sequenceDiagram`。

如果当前是普通控制台，推荐输出：

```text
Diagram saved:
- docs/login-refresh-race.md
- docs/login-refresh-race.html

Open docs/login-refresh-race.html in a browser for a rendered view.
```

如果当前界面支持 Mermaid 渲染，可以直接输出：

```mermaid
sequenceDiagram
  participant UI as Frontend
  participant API
  participant Auth
  UI->>API: Request with expired token
  API-->>UI: 401
  par Refresh call A
    UI->>Auth: Refresh token
  and Refresh call B
    UI->>Auth: Concurrent refresh
  end
  Auth-->>UI: Newer token response
  Auth-->>UI: Older token response
  Note over UI: Older response must be ignored
  UI->>API: Retry with current token
```

## 安装方式

将整个目录复制或克隆到目标助手/运行时支持的 skill 目录中即可。

推荐包结构：

```text
mermaid-visualizer/
  SKILL.md
  README.md
  README.zh-CN.md
  agents/openai.yaml
  examples/demo.md
  references/visual-patterns.md
  scripts/write_mermaid_doc.py
```

其中：

- `SKILL.md` 是核心 skill 说明，负责触发和执行规则。
- `README.md` 是英文说明。
- `README.zh-CN.md` 是中文说明。
- `agents/openai.yaml` 是可选 UI 元数据，供支持该格式的运行时使用。
- `examples/demo.md` 提供可复用示例。
- `references/visual-patterns.md` 提供场景到图类型的决策矩阵和模板。
- `scripts/write_mermaid_doc.py` 是可选辅助脚本。

## 设计原则

- 合适的图优先，不机械默认流程图。
- 能渲染时展示图，不能渲染时给文件路径。
- 普通控制台不默认打印原始 Mermaid。
- 不绑定特定助手、IDE、操作系统或代码托管平台。
- 不编造输入中不存在的信息。
- 遇到不确定内容，在图中明确标注“待确认”。
- 节点标签尽量短，复杂内容拆成多个节点。
- 用户使用中文时，优先输出中文节点标签。
