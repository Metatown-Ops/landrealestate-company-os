# LandRealestate · Company AI OS

当前教学排程状态：06:00采集、07:00排名、08:00内容制作已由Owner于2026-12-05全部暂停，不再自动执行。保留Skills、已生成文件与停用配置，不自行恢复。

LandRealestate 的公司知识与运营工作空间。以 Markdown 保存可复用的公司资料、规则、业务流程和项目记录，供团队与 AI 协作使用。

## 公司概况

- 公司名称：LandRealestate
- 成立年份：2022 年
- 业务：房地产开发、房地产中介及商业装修
- 办公地址：440 Collins Street, Melbourne, Australia

以上信息由公司负责人提供；法律实体名称、ABN/ACN、牌照、邮编及具体楼层等尚未提供，不应自行推断。

## 目录与入口

| 目录 | 内容 | 入口 |
| --- | --- | --- |
| `knowledge/skills/` | 项目级 Skills 唯一正文；`.agents/skills` 仅作为目录链接 | [Skills](knowledge/skills/README.md) |
| `company/` | 公司资料、业务范围、规则、品牌口径和视觉规范 | [公司资料](company/README.md) |
| `projects/` | 各个独立项目的资料与交付记录 | [项目管理](projects/README.md) |
| `operations/` | 公司持续运营、业务流程与台账 | [运营中心](operations/README.md) |
| `knowledge/` | 独立员工知识库 submodule：市场研究、专业知识和外部资料 | [知识库](knowledge/README.md) |
| `templates/` | 项目、会议、决策和流程模板 | [模板库](templates/README.md) |
| `archive/` | 已结束项目与被替代资料 | [归档说明](archive/README.md) |

## 开始使用

1. 查看 [公司档案](company/profile.md) 与 [工作规则](company/rules.md)。
2. 新项目从 [项目管理](projects/README.md) 进入，以模板创建独立目录。
3. 日常工作写入对应运营目录，项目专属记录保留在该项目下。
4. 重要决定使用 [决策记录模板](templates/decision-record.md)，保留来源和确认人。

## AI 查询路径

先阅读当前目录 README，再沿目录索引逐层查找。每个工作资料目录均有 README，介绍该层结构和内容；新增目录时同步建立 README，新增或移动内容时同步更新索引。项目总登记保存在 [项目中心](projects/README.md)，每次新增项目都须登记。

## 资料归档 Skill

在本工作空间中提供公司或项目资料（文字、网址或附件）后，AI 自动使用 `landrealestate-memory-intake` 按现有结构归档并更新 README 索引，无需每次指定 Skill。用户明确要求不保存时遵从；仅查询、总结或讨论且未提供新资料时不写入。入口：[Skill 说明](knowledge/skills/landrealestate-memory-intake/README.md)。此 Skill 正文统一保存在共享知识库，仅服务 LandRealestate 公司与项目。

## 客户 CRM

提供自己的客户或联系人资料时自动使用 [CRM Skill](knowledge/skills/landrealestate-crm/README.md) 录入和更新；也可直接查询客户信息。入口：[客户登记与记忆](operations/clients/README.md)。每人一份 Markdown 主档案，保留项目关系、沟通历史和待确认事项。

## 商业装修项目级 Skills

通过[项目 Skills 登记](knowledge/skills/README.md#商业装修-skills-登记)查找 23 个商业装修 Skills。收到装修设计 PDF 时自动使用[整份 PDF 算量工作流](knowledge/skills/landrealestate-fitout-pdf-workflow/SKILL.md)，单项图纸算量使用[算量 Skill](knowledge/skills/landrealestate-fitout-takeoff/SKILL.md)，维护材料、供应商及价格使用[分项维护 Skill](knowledge/skills/landrealestate-fitout-items/SKILL.md)，专业节点见[工种清单](knowledge/skills/landrealestate-fitout-items/rules-index.md)。相关公司资料集中在[商业装修分项库](knowledge/commercial-fitout/README.md)。

## Skills 的统一来源

项目级 Skills 唯一维护在 [knowledge/skills/](knowledge/skills/README.md)，根 `.agents/skills` 只指向该目录。Knowledge 单独 checkout 也有自己的发现入口，员工与 Company OS 使用同一份正文。

每次创建、更新、迁移或重命名 Skill，自动应用 [landrealestate-skills-sot](knowledge/skills/landrealestate-skills-sot/SKILL.md)，按[完整流程](knowledge/workflows/skills-sot.md)维护索引与受影响规则。共享方法不携带真实 CRM、财务台账或项目原件。

## GitHub 仓库

Company OS 使用私有仓库 [Metatown-Ops/landrealestate-company-os](https://github.com/Metatown-Ops/landrealestate-company-os)，员工知识库使用同一 organization 下的私有仓库 [Metatown-Ops/landrealestate-knowledge](https://github.com/Metatown-Ops/landrealestate-knowledge)。两仓库均在 `main` 维护；本仓库通过 `knowledge/` submodule 引用知识库的确定提交。员工可单独访问知识库，不需要克隆 Company OS。仓库记录、权限现状与操作边界见 [仓库记录](operations/admin/github-repository.md)。

克隆完整工作空间（需具备 Company OS、knowledge 及其 scheduler 私有仓库的访问权限）：

```sh
git clone --recurse-submodules https://github.com/Metatown-Ops/landrealestate-company-os.git
```

已有 checkout 初始化知识库，或将其同步到主仓库记录的版本：

```sh
git submodule update --init --recursive -- knowledge
```

知识库在其独立 `main` 修改；获得提交与推送授权后先同步知识库，再在主仓库更新 `knowledge` 指针。主仓库的普通 pull 不会自动取到知识库最新提交，`branch = main` 也不表示自动跟随远端。不要在有本地改动时强制更新子模块。

Knowledge 内另有独立的 [scheduler 子模块](knowledge/scheduler/README.md)，远端为 [Metatown-Ops/landrealestate-scheduler](https://github.com/Metatown-Ops/landrealestate-scheduler)。三层提交指针按 scheduler → knowledge → Company OS 顺序更新。已配置每日 06:00（布里斯班）的 Codex 墨尔本热点选题任务，固定 Sol 6.1 Medium，并获授权自动上传日报与同步父指针；运行成果见 scheduler 的 news/ 日期索引。

## 维护约定

- AI 工作前阅读 [AGENTS.md](AGENTS.md)；修改公司资料前同时阅读 [company/AGENTS.md](company/AGENTS.md)。
- 公司事实以 `company/` 为统一来源，其他文档引用原文件，避免重复维护。
- 日期使用 `YYYY-MM-DD`；日常业务时间按 `Australia/Melbourne`，保留夏令时影响。
- 敏感资料不直接存入通用知识库；凭据使用专用凭据管理工具。
- 这是文档工作空间，已提供本地 Markdown 客户记忆，尚未连接外部 CRM、财务系统、邮件或发布服务。

## 当前目录结构与内容

以下仅登记实际存在的文件和子目录。

| 文件或目录 | 内容说明 |
| --- | --- |
| [.gitmodules](.gitmodules) | 员工知识库 submodule 的路径、远端和分支配置 |
| [.gitignore](.gitignore) | 本机杂项、凭据及临时文件的版本控制排除规则 |
| [.agents/](.agents/README.md) | 项目 AI 配置与本公司专用 Skills |
| [archive/](archive/README.md) | 归档；进入其 README 查看下级索引 |
| [company/](company/README.md) | 公司资料与规则；进入其 README 查看下级索引 |
| [knowledge/](knowledge/README.md) | 独立员工知识库 submodule；进入其 README 查看下级索引 |
| [operations/](operations/README.md) | 公司运营中心；进入其 README 查看下级索引 |
| [projects/](projects/README.md) | 项目中心；进入其 README 查看下级索引 |
| [templates/](templates/README.md) | 模板库；进入其 README 查看下级索引 |
| [website/](website/README.md) | 英文公司官网源码、内容与响应式组件 |
| [scripts/](scripts/README.md) | 网站公开文件打包与检查 |
| [.github/](.github/README.md) | GitHub Actions 云端 Netlify 发布流程 |
| [AGENTS.md](AGENTS.md) | 本范围 AI 工作规则 |
| [CLAUDE.md](CLAUDE.md) | Claude Code 入口：导入 AGENTS.md，并说明 Skill 读取方式与资料结构 |
| [README.md](README.md) | 本目录用途、内容索引与维护说明 |

## 本目录索引维护

AI 先通过本页定位资料，再打开对应文件。新增、移动、重命名或归档内容时，同步更新本页索引及受影响的上级 README；新增子目录时同步创建该目录的 README。完整内容保留在原始文件，本页只维护摘要与入口。

## Topics两阶段任务

06:00只采集热点topics与必要事实、来源；07:00独立rubric评分、排priority。时区Australia/Brisbane，模型Sol 6.1 Medium。分别保存scheduler的news/和priorities/日期目录，均不做文案、钩子、脚本或成稿，并按既有授权自动上传main及同步父指针。

## 08:00 分媒体内容制作

在06:00采集与07:00排名之后，08:00使用最高有效priority的ready topics，制作公众号中文、网站中文与英文文章、小红书中文笔记；先MD再带图HTML，使用独立配图和去AI味Skills。成果归档scheduler/content/并按授权自动上传main，不直接发布媒体或部署网站。
