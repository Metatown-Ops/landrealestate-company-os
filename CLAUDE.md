# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

@AGENTS.md

## 这是什么仓库

LandRealestate 的 Company AI OS：以 Markdown 管理公司知识与运营的工作空间（房地产开发、中介、商业装修），也包含 `website/` 官网源码和 `scripts/` 本地工具。当前 GitHub Actions 部署流程仅支持手动触发，未明确要求部署时不得触发。远端为私有仓库 `Metatown-Ops/landrealestate-company-os`，分支 `main`。

上面导入的根 `AGENTS.md` 是规则的统一来源，本文件只补充 Claude Code 需要的结构说明，不重复其中条款。进入 `company/` 或 `projects/<slug>/` 时还要读该目录自己的 `AGENTS.md`。

## 更新和发布

按根 [AGENTS.md](AGENTS.md#owner-硬规则更新与部署直接走-main2026-11-21) 同步最新 `origin/main`，在 `main` 直接处理更新和任务内冲突。提交、推送及获准的 GitHub Actions 部署均使用 `main`，不得建分支或 PR。部署须有明确授权。

## 项目级 Skills

项目 Skills 的唯一正文在 [knowledge/skills/](knowledge/skills/README.md)，根 `.agents/skills` 是指向该目录的链接。当任务符合触发条件时，读取对应 SKILL.md；创建、更新、迁移或改名时先执行 [SOT 流程 Skill](knowledge/skills/landrealestate-skills-sot/SKILL.md)。业务根目录按[路径约定](knowledge/skills/workspace-context.md)核实，不能按旧 Skill 层级推算。

| 触发 | 读取 |
| --- | --- |
| 对已采集topics打分、排priority | [独立评分Skill](knowledge/skills/landrealestate-topics-rubric/SKILL.md) |
| 收集墨尔本热点新闻或有传播潜力的内容选题 | [热点选题 Skill](knowledge/skills/landrealestate-melbourne-hot-topics/SKILL.md) |
| 用户提供公司或项目资料（文字、网址、附件） | [资料归档 Skill](knowledge/skills/landrealestate-memory-intake/SKILL.md) |
| 客户或联系人资料、沟通更新、客户查询 | [CRM Skill](knowledge/skills/landrealestate-crm/SKILL.md) |
| 收到新的装修设计 PDF，逐页整理并计算整套工程量 | [整份装修 PDF 算量工作流](knowledge/skills/landrealestate-fitout-pdf-workflow/SKILL.md)，自动调用下方算量 Skill |
| 从装修设计图计算面积、长度、件数，导出量图或数量表 | [装修图纸算量 Skill](knowledge/skills/landrealestate-fitout-takeoff/SKILL.md) |
| 单项或批量维护装修分项、图片、描述、备注、供应商或价格 | [装修分项维护 Skill](knowledge/skills/landrealestate-fitout-items/SKILL.md) |
| 核对具体工种、材料做法或施工节点 | [独立专业 Skills 索引](knowledge/skills/landrealestate-fitout-items/rules-index.md) |

商业装修清单共 23 个项目级 Skills，包含整份 PDF 自动算量、图纸算量、分项维护及 20 个独立专业 Skill。房间、构件或工种范围按用户指示。算量时使用当前客户端已接入的 OpenTakeoff MCP。当前工作机的 Codex MCP 配置保存在本机 `.codex/config.toml`。其他工作机可按 [OpenTakeoff 的接入说明](https://github.com/Kentucky-ai/opentakeoff/blob/main/docs/CONNECT.md) 配置，Claude Code 以该会话实际连接为准。工具不可用时，按算量 Skill 继续处理图纸标注能支持的数量并注明方法。

## 资料之间的关系

- **README 即索引。** 每个目录的 `README.md` 登记该层实际存在的文件。查资料从根 README 逐层向下；任何新增、移动、重命名都要在同一次任务里更新所属 README 和受影响的上级索引。新项目还要登记到 `projects/README.md` 的项目表。
- **事实只有一个来源。** 公司身份在 `company/profile.md`，业务范围在 `company/services.md`；每个项目的当前事实汇总在其 `SOT.md`，`research/` 与原始 PDF 是证据。其他文档链接过去，不复制。
- **装修分项跨四处，用图纸编号串联：**
  - `knowledge/commercial-fitout/items/` — 公司长期分项卡片（首批 103 项），`suppliers/` 和 `images/` 为独立档案，分项卡片只链接不复制；
  - `projects/midea-oakleigh-showroom-reference/` — 这些分项的出处案例，保留原始规格和技术细节；
  - `operations/finance/fitout-item-prices/prices.local.json` — 成本与销售价，仅存本机；
  - `knowledge/skills/landrealestate-fitout-*` — 共享工种规则，根发现入口只引用该处。
- **客户档案** 每人一份 `operations/clients/records/CRM-NNNN.md`，编号稳定不随改名变化，登记表在 `operations/clients/README.md`。Skill 目录不存放任何客户或公司事实。

## 容易踩的地方

- `prices.local.json` 被其目录内的 `.gitignore` 排除，金额不得写进任何会被提交的 Markdown。
- 公司设计提案及其静态预览如在当前工作区提供，修改时同步核对。经营资料以中文为主。
- 文档日期用 `YYYY-MM-DD`，业务时间按 `Australia/Melbourne`。
- 公司的法律实体名称、ABN/ACN、牌照、楼层等尚未提供；LandRealestate 在 Koya Residences 中的角色也未确认。遇到这类空缺写“待确认”，不要推断。

06:00只生成topics，不生成文案、钩子、脚本或成稿；07:00独立评分排序，分别归档news/与priorities/。

08:00内容制作自动读取 [landrealestate-content-production](knowledge/skills/landrealestate-content-production/SKILL.md)，编排分媒体、配图与自然编辑；06:00／07:00保持topics-only与排名范围。
