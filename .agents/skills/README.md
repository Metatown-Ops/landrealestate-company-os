# LandRealestate 项目级 Skills

本目录中的 Skill 服务于 LandRealestate 公司与其项目。使用前遵守根目录 [AGENTS.md](../../AGENTS.md)。

| Skill 或文件 | 用途与入口 |
| --- | --- |
| [landrealestate-memory-intake/](landrealestate-memory-intake/README.md) | 将提供的公司及项目资料分类归档，维护 README 索引 |
| [landrealestate-crm/](landrealestate-crm/README.md) | 客户资料录入、查询、更新、项目关系和跟进记忆 |
| [landrealestate-fitout-items/](landrealestate-fitout-items/README.md) | 装修分项、图片、供应商及价格维护，含独立工种和节点规则 |
| [landrealestate-fitout-takeoff/](landrealestate-fitout-takeoff/README.md) | 按装修图纸独立算量，输出有图面出处的面积、长度和件数 |
| [landrealestate-fitout-pdf-workflow/](landrealestate-fitout-pdf-workflow/README.md) | 收到装修设计 PDF 时自动调用图纸算量，逐页输出全套工程量 |
| [README.md](README.md) | 本目录 Skill 登记与使用说明 |

在本项目提供公司或项目资料时自动使用此 Skill，分类保存并更新 README，无需每次指定；也可显式调用 `$landrealestate-memory-intake`。

客户资料与客户查询自动使用 `landrealestate-crm`，装修分项、供应商与价格使用 `landrealestate-fitout-items`，专业规则见[装修规则索引](landrealestate-fitout-items/rules-index.md)。图纸算量使用 `landrealestate-fitout-takeoff`。提供新的装修设计 PDF 时自动使用 `landrealestate-fitout-pdf-workflow`，由它调用算量 Skill。其余资料按 `landrealestate-memory-intake` 分类。

## 商业装修 Skills 登记

2026-11-21 在 LandREA 项目内建立 **23 个商业装修 Skills**，以下四类入口合计覆盖全部：

| 分类 | 数量 | 工作内容 |
| --- | ---: | --- |
| [装修分项维护](landrealestate-fitout-items/SKILL.md) | 1 | 单项或批量维护分项、描述、备注、图片、供应商和价格 |
| [整份装修 PDF 自动算量](landrealestate-fitout-pdf-workflow/SKILL.md) | 1 | 逐页检查装修 PDF、调用图纸算量并跨页去重汇总 |
| [装修图纸算量](landrealestate-fitout-takeoff/SKILL.md) | 1 | 根据平立剖图和节点图算面积、长度、件数，输出量图证据 |
| [独立专业 Skills 完整清单](landrealestate-fitout-items/rules-index.md) | 20 | 从拆改、地面、饰面、隔墙与柜体，到机电、消防、无障碍与展示设备；逐项链接对应 SKILL.md |

项目使用说明见 [AGENTS.md](../../AGENTS.md) 与 [CLAUDE.md](../../CLAUDE.md)。

新增或调整 Skill 时更新本表；每个 Skill 目录有 README 和 SKILL.md。此目录不存放客户、项目或公司事实原文。
