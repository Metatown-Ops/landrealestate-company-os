# Company AI OS GitHub 仓库

- 记录日期：2026-11-16。
- 来源：Owner 指定 GitHub 组织，本次通过 GitHub API 创建并回读核实。
- 组织：[Metatown-Ops](https://github.com/orgs/Metatown-Ops/repositories)。
- 仓库：[landrealestate-company-os](https://github.com/Metatown-Ops/landrealestate-company-os)。
- 完整名称：`Metatown-Ops/landrealestate-company-os`。
- 可见性：Private（私有）。私有仓库仍受组织权限管理，不代表仅 Owner 可访问。
- 用途：LandRealestate 公司知识、项目 SOT、客户 CRM 和项目级 AI Skills 的统一仓库。
- 默认与本地工作分支：main。
- 当前本地资料目录：`/Users/lightman/Documents/sites/LandREA`。

## 首次资料上传范围与授权

2026-11-16，Owner 明确要求将整个本地 Company AI OS 提交并上传到此私有仓库，包括公司资料、Koya 项目及原始 PDF、CRM 客户档案和项目级 Skills；不触发 CI 或部署。

本地工作空间已初始化为 main 并关联此 origin。创建时仓库为空，首次 fetch 确认尚无远端 main 提交；本次上传为建立首个提交，不涉及合并旧任务分支。

## 同步与执行边界

- 原始 PDF 一并纳入版本管理；本机系统杂项、凭据及临时文件通过根 `.gitignore` 排除。
- 该仓库没有配置 GitHub Actions workflow，首个提交前无启用的本地 Git hooks，也无仓库 webhook；提交信息包含 `[skip ci]`。
- GitHub 组织 webhook 清单因当前 CLI 缺少 `admin:org_hook` scope 无法读取，未扩展令牌权限。
- 上传后应回读远端 main，核对其 SHA、文件树、私有可见性和 Actions 运行记录。以实际 Git 及 GitHub 状态判断同步结果，不将文档描述作为已上传证据。
- 本次授权仅用于首次完整提交与上传，后续提交、推送及任何 CI/CD 操作仍遵守 Owner 授权规则。不配置 workflow，不运行本机 CI，也不部署。
