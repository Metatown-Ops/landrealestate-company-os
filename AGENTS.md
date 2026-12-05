# LandRealestate AI 工作说明

## 适用范围

本文件适用于整个工作空间。进入子目录时同时遵守其中的 `AGENTS.md`。Owner 在当前任务中的明确指令优先；本文件不扩展任何业务操作授权。

## Owner 硬规则：更新与部署直接走 main（2026-11-21）

- 本项目所有更新直接在 `main` 上处理。获得提交或推送授权时直接提交到 `main` 并推送至 `origin/main`。禁止为任务创建或沿用功能分支、以分支提交变更或创建 PR。
- 每次开始更新前检查根仓库及本次实际涉及的独立仓库的分支和工作区。干净且在 `main` 时可执行一次 `git pull --ff-only --no-recurse-submodules origin main`。若本次已 fetch，则从已核实的 `origin/main` 做安全的快进或同步，无需再次拉取。发现未提交内容先保护已有修改，并确认本地包含本次核实的远端提交。
- 更新与远端有冲突时，在任务范围内自行核对并解决，保留远端有效改动及本地授权修改，再用最终差异和适用检查复核。保留其他任务的工作；禁止强推、强切、重置或丢弃无关改动。遇到权限或分支保护阻止直接推送时，报告具体阻碍。
- 获得明确部署授权后，使用 `origin/main` 的实际提交走既有 GitHub Actions 云端发布流程并回读生产。仅要求修改、提交或推送时仍不得触发 CI/CD 或部署。该规则不会扩大提交、推送或部署的授权范围。

## 项目级 Skills 的唯一来源（Owner 2026-12-05）

- 本仓库是 Company OS / meta / root repo；项目级 Skills 的正文与资源唯一保存在独立共享仓库 `Metatown-Ops/landrealestate-knowledge` 的 `skills/<name>/`，本 checkout 对应 `knowledge/skills/<name>/`。
- 根 `.agents/skills` 只保留指向 `../knowledge/skills` 的目录符号链接。不得在根仓库、项目子目录或用户级目录新增同一 Skill 的实体副本；新增 Skill 后该入口直接发现统一目录。
- 每次创建、更新、迁移、改名项目 Skill 或调整其入口时，自动先读 [landrealestate-skills-sot](knowledge/skills/landrealestate-skills-sot/SKILL.md)，按其步骤维护正文、资源、README、登记和受影响规则。
- 两仓库分别检查 main 与工作区。Company OS 的业务规则仍在本 AGENTS.md 维护；共享 Skills 的维护规则在 [knowledge/AGENTS.md](knowledge/AGENTS.md)，完整流程以 [knowledge/workflows/skills-sot.md](knowledge/workflows/skills-sot.md) 为准，入口不复制流程正文。
- 未初始化 knowledge 时先读取 `.gitmodules` 并用 `git submodule update --init -- knowledge` 获取父仓库记录版本，不创建本地替代副本。需要更新 Skills 时先按 main 规则处理 detached 状态；不要对有修改的子模块强切或重置。
- 仅有修改授权时保留两仓库本地差异。获得提交与推送授权后，先推送 knowledge main 并核对远端 SHA，再更新本仓库 submodule 指针；不可先引用未上传子提交。此规则不授权提交、推送、CI/CD 或部署。

## 开始工作

1. 阅读根目录 `README.md`，再阅读 `company/profile.md` 与 `company/rules.md`。
2. 沿根目录和各级目录的 `README.md` 索引找到相关业务或项目，先了解已有资料再修改。
3. 区分公司负责人已确认事实、外部来源信息、待确认信息和建议，不将建议写成公司既定政策。
4. 文档任务不要求初始化 Git；涉及仓库更新时，遵守上方 main 规则，保护未提交工作。

## 墨尔本热点选题

每日或手动收集墨尔本房产、租房、城市生活的热点与可能有传播潜力的 topics 时，自动读取 [landrealestate-melbourne-hot-topics](knowledge/skills/landrealestate-melbourne-hot-topics/SKILL.md)。方法唯一维护在 knowledge/skills；报告按日期写入独立 scheduler 仓库的 news/，不混入 Skills 正文或 CRM，不自动发布或推送。

## 本公司资料归档 Skill

当用户在本工作空间提供 LandRealestate 公司或项目资料（文字、网址或附件）时，自动读取并使用 [.agents/skills/landrealestate-memory-intake/SKILL.md](knowledge/skills/landrealestate-memory-intake/SKILL.md)。无需用户每次指定 Skill 或额外说“保存”；同步更新对应 README、受影响上级索引及项目登记。用户明确说不保存时遵从；仅查询、总结或讨论且未提供新资料时不自动写入。此 Skill 正文位于共享知识库，只在本公司与项目范围生效，不安装或写入用户级 Skill 与全局记忆。

## 客户 CRM Skill

收到 Owner 的客户或业务联系人资料、语音转写、沟通更新，或查询客户的请求时，自动使用 [.agents/skills/landrealestate-crm/SKILL.md](knowledge/skills/landrealestate-crm/SKILL.md)。客户主记忆保存在 `operations/clients/records/`，客户总登记保存在该目录上级 README。CRM 专门处理客户事项，普通归档 Skill 负责其他公司和项目资料，避免重复落盘。查询不更改客户事实，身份或日期有歧义时保留待确认，不补造信息。

## 商业装修项目级 Skills

本工作空间在 2026-11-21 建立 23 个商业装修 Skills。完整清单见[项目 Skills 登记](knowledge/skills/README.md)，包括下列三个入口和 20 个独立专业 Skill。

| 任务 | 入口 |
| --- | --- |
| 收到新的装修设计 PDF 时自动逐页算整套图，明确指定范围时遵照该范围 | [landrealestate-fitout-pdf-workflow](knowledge/skills/landrealestate-fitout-pdf-workflow/SKILL.md)，调用现有图纸算量 Skill |
| 按设计图算面积、长度及件数，导出量图和数量表 | [landrealestate-fitout-takeoff](knowledge/skills/landrealestate-fitout-takeoff/SKILL.md)，优先使用项目已配置的 OpenTakeoff MCP |
| 单项或批量更新分项、描述、备注、图片、供应商、成本或销售价 | [landrealestate-fitout-items](knowledge/skills/landrealestate-fitout-items/SKILL.md) |
| 根据具体工种或节点确定处理方式 | [20 个独立专业 Skill](knowledge/skills/landrealestate-fitout-items/rules-index.md)，按实际涉及的工种查阅 |

算量结果按材料或工作编号关联[公司装修分项库](knowledge/commercial-fitout/README.md)，需要计价时才从[受限价格台账](operations/finance/fitout-item-prices/README.md)核对适用单价。图纸、原始规格和施工责任证据保留在对应项目目录。

## 内容与归档

- 公司事实和公司级政策存入 `company/`；持续运营存入 `operations/`；具体项目存入 `projects/<project-slug>/`。
- 用 Markdown 记录信息，使用清晰标题、相对链接和可追溯来源。
- 不编造公司实体、资质、牌照、交易、客户、员工、财务数据或项目成果。
- 外部市场数据、房源价格、规划信息等必须记录来源与核实日期；过期信息不得当作当前事实。
- 重要业务决定记录日期、决定内容、确认人及影响。被替代内容保留历史或移入归档，不无声覆盖。
- 不主动批量修改其他项目，不自动提交、推送、合并、触发 CI/CD 或部署。

## 每个目录的 README 与索引维护

- 每个工作资料目录必须有自己的 `README.md`，包括后续新增项目及其资料子目录。Git 元数据、依赖缓存和工具自动生成目录不作为公司资料目录管理。
- README 是 AI 查询该目录的第一入口，须说明用途、实际文件与子目录、内容摘要及阅读路径；不能只写一个目录名称。
- 新建目录时同步创建 README，可使用 `templates/folder-readme.md`；实际内容与规划结构分开，不把尚未创建的路径登记为现有资料。
- 新增、移动、重命名或归档文件与子目录时，在同一次任务中更新所属目录 README；如上级索引受到影响，也同步更新上级索引和链接。
- 新增项目时，必须在 `projects/README.md` 的项目登记表记录名称、目录链接、用途、状态和更新日期；项目阶段变化时同步更新登记。
- 每个项目 README 说明目标、当前阶段、关键文件、成果入口和子目录；各资料子目录 README 继续维护该层索引。
- 索引仅保留查找所需的摘要和链接，完整事实与业务记录保留在原文，不在多个 README 中复制维护。
- 完成文件整理后核对：各资料目录有 README、登记与实际文件一致、相对链接可打开。不得填写虚假的核对日期或项目状态。

## 业务与隐私边界

- 未获明确授权，不对外发送消息、发布房源、签约、付款、报名或修改真实业务系统。
- 密钥、密码、访问令牌不写入 Markdown。客户身份证件、银行资料及完整合同放在获授权的受限系统，通用文档仅保留必要摘要与受控位置。
- 法律、税务、融资、规划与合同结论须有可核实依据；需要专业意见时记录待确认问题，不冒充专业签署结论。
- 网站或用户界面工作遵守 Owner 的成果展示和文案规则；内部实施与验收说明保留在内部文档。

## 交付

报告实际新增或修改的文件、已核对内容与待补信息。文档建立不代表公司数据已补全、系统已接通、业务已执行或产品已上线。


## 墨尔本热点日报自动 Git 上传授权（Owner 2026-12-05）

Owner 明确要求本定时任务每轮完成后自动提交、推送到 main，不逐次请求批准。范围为 scheduler 的当期 news/ 报告及索引，以及按 scheduler → knowledge → Company OS 顺序更新的必要子模块指针；不捎带其他任务修改、不强推、不触发 CI/CD 或部署。具体核对与失败处理以唯一 [热点选题 Skill](knowledge/skills/landrealestate-melbourne-hot-topics/SKILL.md) 为准。此长期授权只适用于该日报，不自动扩展到其他代码、Skills 或排程定义修改。


## Topics-only 与独立优先级阶段（Owner 2026-12-05）

06:00热点日报只采集topics及必要事实、来源、相关人群、时间与待核点，不评分、不写文案、钩子、脚本或成稿。07:00排名任务自动读取 [landrealestate-topics-rubric](knowledge/skills/landrealestate-topics-rubric/SKILL.md)，独立评估七维分数并排priority。模型均固定gpt-6.1-sol / medium。两阶段分别写scheduler/news/与scheduler/priorities/，均已授权每轮自动上传main及同步必要父指针，无需逐次批准；不扩展到社媒发布、CI或部署。


## 08:00 内容制作阶段（Owner 2026-12-05）

06:00只采集topics，07:00只评分；每日08:00再读取当日有效排名，自动调用 [landrealestate-content-production](knowledge/skills/landrealestate-content-production/SKILL.md)及公众号、网站双语、小红书、配图、独立去AI味Skills，制作最高priority的ready topics。先Markdown，再完成真实配图和HTML；可多topic，但不凑量。模型沿用gpt-6.1-sol / medium。

Owner对本日报流程的自动main上传授权覆盖本阶段content/稿件、图片、元信息、索引和必要父指针；不逐次批准，不捎带其他任务。该授权不包含直接发布媒体平台、CMS写入、网站部署、CI或计费图片API。内置image_gen可按需要用于相关插画；真实性、版权和未完成项如实记录，不在正文加入工程标签或编亲历降低AI味。
