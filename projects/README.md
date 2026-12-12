# 项目中心

每个独立项目使用单独目录，不将公司全部工作混在一个文件中。已登记项目见下表。

## 项目登记

每次创建项目时，同步在下表新增记录；项目更名、阶段变化、移动或归档时更新原记录及链接。

| 项目名称 | 项目目录与首页 | 用途或目标 | 当前状态 | 更新日期 |
| --- | --- | --- | --- | --- |
| LandRealestate 公司官网 | [company-website/](company-website/README.md) | 英文官网、三条业务成果与咨询入口 | 官网已部署并回读；成果与真实联系渠道待补 | 2026-11-21 |
| 工地签到工具 | [site-attendance/](site-attendance/README.md) | 工程项目（装修/商业/民用）现场管理：签到、共享工作/照片/录音/视频/交接、日报、Invoice 与分发 | PRD v0.11（含本地 Timesheet MCP）；P0 Web（签到闭环）本机开发中，未部署 | 2026-12-12 |
| Koya Residences | [company-website/](company-website/README.md) | 官网 PRD、实施边界与验收要求 |
| [koya-residences/](koya-residences/README.md) | 房地产项目资料与后续工作管理 | 已建立 [SOT](koya-residences/SOT.md)；已收四份户型图；公司职责待补充 | 2026-11-16 |
| Midea Showroom · Oakleigh | [midea-oakleigh-showroom-reference/](midea-oakleigh-showroom-reference/README.md) | 客户提供的第三方商业装修案例，供拆项、估价与选材参考 | 44 页图纸已梳理；施工及公司参与待确认 | 2026-11-21 |

AI 查询项目时先查此表，再进入项目 README，按其索引读取相关文件。已归档项目保留登记并将链接指向归档位置。

## 新项目目录

使用稳定的英文短名，例如 `projects/<project-slug>/`，在项目首页保存正式中文或英文名称。

```text
<project-slug>/
├── README.md          项目简介、状态、负责人及文件入口
├── AGENTS.md          该项目的 AI 约束与操作边界
├── brief.md           目标、范围、成果及验收标准
├── research/          尽调、市场和来源资料
├── documents/         项目文档与受控资料索引
├── meetings/          会议纪要
├── decisions/         重要决定
├── tasks/             执行计划与跟进
└── deliverables/      可查看的最终成果及验收记录
```

上面是新项目的规划结构，并非已存在项目。每个实际创建的子目录（如 `research/`、`meetings/`）都必须有 README，介绍该层结构与内容。

按实际需要创建项目目录，不预建没有真实内容的业务项目。

## 建立步骤

1. 从 [项目说明模板](../templates/project-brief.md) 建立 `brief.md`。
2. 创建 `README.md`，说明负责人、当前阶段、下一步、实际文件与子目录以及成果入口，并在本页项目登记表新增记录。
3. 从 [项目 AI 说明模板](../templates/project-agents.md) 建立 `AGENTS.md`，保留根目录约束。
4. 每个资料子目录创建 README；新增文件时同步更新所属目录索引。原始材料标注来源；受限材料只保存必要索引。
5. 完成后记录具体成果、核对依据与未完成事项，再按归档规则处理。

如果项目包含独立代码仓库，修改前须分别检查该仓库状态和最新 main，不能用根目录状态代替。

## 当前目录结构与内容

以下仅登记实际存在的文件和子目录。

| 文件或目录 | 内容说明 |
| --- | --- |
| [koya-residences/](koya-residences/README.md) | Koya Residences 项目 SOT、原始资料及 AI 规则 |
| [site-attendance/](site-attendance/README.md) | 工地现场管理工具 PRD、技术方案与工作指引；独立私有仓库，以 submodule 挂载 |
| [midea-oakleigh-showroom-reference/](midea-oakleigh-showroom-reference/README.md) | 美的商业展厅案例、分项、技术细节、品牌与图纸索引 |
| [README.md](README.md) | 本目录用途、内容索引与维护说明 |

## 本目录索引维护

AI 先通过本页定位资料，再打开对应文件。新增、移动、重命名或归档内容时，同步更新本页索引及受影响的上级 README；新增子目录时同步创建该目录的 README。完整内容保留在原始文件，本页只维护摘要与入口。
