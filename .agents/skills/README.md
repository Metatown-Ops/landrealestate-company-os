# LandRealestate 项目级 Skills

本目录中的 Skill 服务于 LandRealestate 公司与其项目。使用前遵守根目录 [AGENTS.md](../../AGENTS.md)。

| Skill 或文件 | 用途与入口 |
| --- | --- |
| [landrealestate-memory-intake/](landrealestate-memory-intake/README.md) | 将提供的公司及项目资料分类归档，维护 README 索引 |
| [landrealestate-crm/](landrealestate-crm/README.md) | 客户资料录入、查询、更新、项目关系和跟进记忆 |
| [README.md](README.md) | 本目录 Skill 登记与使用说明 |

在本项目提供公司或项目资料时自动使用此 Skill，分类保存并更新 README，无需每次指定；也可显式调用 `$landrealestate-memory-intake`。

客户资料与客户查询自动使用 `landrealestate-crm`，其余资料按 `landrealestate-memory-intake` 分类。

新增或调整 Skill 时更新本表；每个 Skill 目录有 README 和 SKILL.md。此目录不存放客户、项目或公司事实原文。
