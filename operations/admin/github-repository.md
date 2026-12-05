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


## 员工知识库独立仓库与 submodule（2026-12-05）

Owner 要求把现有 `knowledge/` 拆成供员工阅读的仓库，放在同一 organization，并在 Company OS 内作为 submodule 使用。

- 独立私有仓库：[Metatown-Ops/landrealestate-knowledge](https://github.com/Metatown-Ops/landrealestate-knowledge)，默认分支 `main`。
- 主仓库保留原 `knowledge/` 路径，通过根 `.gitmodules` 和 Git gitlink 记录独立仓库提交。
- 迁移现有 226 个知识库文件，新增知识库自己的 `AGENTS.md` 和 `.gitignore`。使用独立初始提交，不继承 Company OS 历史；未迁入 CRM、财务价格台账、项目原始 PDF 或项目级 Skills。
- 94 张图片保持原始内容；原有跨主仓库的相对链接改为文字路径引用，保留追溯位置，员工库内的分项、供应商和图片相互链接。
- 员工直接阅读或克隆独立知识库。完整工作空间的初始化方法见[根 README](../../README.md#github-仓库)。

### 权限核实与尚未处理事项

2026-12-05 GitHub API 回读：organization 的 `default_repository_permission` 为 `read`。组织成员通常因基础权限可读私有仓库；创建私有员工库本身不会撤销他们对 Company OS 的既有访问。未修改组织基础权限、主仓库权限、团队或人员授权，也未发送邀请；若需要严格限制员工只能看知识库，需另行确定目标人员或团队及权限调整范围。外部协作者不会仅因同 organization 自动获得新仓库权限。

### CI 与核对范围

主仓库当前仅有手动 `workflow_dispatch` 部署流程，员工知识库无 Actions workflow；两仓库无已启用的本地 Git hooks，仓库 webhook 清单为空。组织 ruleset 查询受当前凭据 scope 限制，未扩大权限。迁移不运行 CI 或部署；提交信息保留 `[skip ci]`。

迁移核对包括知识库所有本地 Markdown 链接、94 张图片内容一致性、资料目录 README、独立仓库文件树及 submodule 的远端提交。此工作为文档仓库结构调整，不涉及产品 UI 或新增成果 Demo。


## 独立 Scheduler 仓库（2026-12-05）

Owner 要求在 knowledge 下新增独立 scheduler 仓库作为 submodule。创建同一 organization 下的私有仓库 [Metatown-Ops/landrealestate-scheduler](https://github.com/Metatown-Ops/landrealestate-scheduler)，默认分支 main，knowledge 内路径为 `scheduler/`，Company OS 中路径为 `knowledge/scheduler/`。

初始提交 `b27888cafd31830f478ad1deb3e9365d393d7326` 包含 README、AGENTS.md、CLAUDE.md 和 .gitignore，仅建立仓库结构、职责和维护规则，没有实现调度引擎或启用任务。独立仓库不导入其他仓库历史或业务资料，Skills 继续使用 knowledge/skills 的唯一来源。

依赖按 scheduler → knowledge → Company OS 顺序上传后更新指针；完整获取使用递归 submodule。README 已同步记录入口与访问权限要求。推送前回读三个仓库的 workflow 与 webhook：knowledge 和 scheduler 无 workflow，Company OS 只有手动部署 workflow；三个仓库 webhook 清单为空、本地无已启用 Git hooks。未触发 CI/CD、未部署或启动本机调度服务。组织现有 Read 基础权限未调整。


## Codex 墨尔本热点选题定时任务（2026-12-05）

Owner 要求每天早上 6 点采集墨尔本房产与城市消息，以可能有传播潜力的 topics 为主，并明确授权每轮自动上传 main、无需逐次批准。项目 Skill 统一维护在 knowledge/skills/landrealestate-melbourne-hot-topics，报告写入 scheduler/news/YYYY/MM/YYYY-MM-DD.md；按 scheduler → knowledge → Company OS 顺序上传本轮报告、索引和必要指针。

已通过 Codex Automations 配置同一任务 automation-3，绑定 LandRealestate 本地项目，固定 gpt-6.1-terra / medium，状态 ACTIVE。每日计划时间为 06:00 Australia/Brisbane；回读首次计划时间为 2026-12-06 06:00，系统实际排队可有小幅浮动。模型要求已进入实际模型字段，不依赖聊天继承。任务定义从工具导出到 scheduler/.codex/automations/melbourne-hot-topics/automation.toml，执行方法只在共享 Skill 维护。

本次未运行首次新闻采集，未产生日报；已配置不代表已执行或已验证传播效果。采集不自动发社媒、不调用付费媒体服务、不触发 CI/CD 或部署；Git 上传仅限日报、索引与必要指针。详情见 [任务定义与核实记录](../../knowledge/scheduler/.codex/automations/melbourne-hot-topics/README.md)。


### 2026-12-05 模型修订与首次即时测试

Owner 后续明确把任务改为 gpt-6.1-sol / medium；当前排程、仓库定义和共享 Skill 均以此为准，先前 Terra 要求被本次指示替代。第一次 CLI 重放在采集前因过严的模型自证条件退出，未生成新闻，运行记录却已确认实际模型匹配原 Terra 设置；本次修正为核对执行器的实际会话记录，并继续使用最新 Sol 设置测试。


### 2026-12-05 Sol Medium 手动重放验收

已使用官方 Codex CLI 重放同一排程提示，实际会话记录确认 gpt-6.1-sol / medium，退出码0。生成并上传首份 `news/2026/12/2026-12-05.md`：6个候选，4个可制作（含1个时效备选），2个待核，优先推荐2个。

日报 scheduler 提交25aaf209e5db07d2f944c34d52d5af32e1eb21e3；knowledge父指针提交002d9a0c00178d7f623e591492a96b3a5db04b7a；Company OS父指针提交32e36ee8d2c368fd8ea07b2392331b1b8ba1afd6。已独立回读远端报告内容、父指针及三个提交的0条Actions记录。

测试了手动执行的内容与Git链路，未测试桌面定时器到点派发；排程仍 ACTIVE，Sol Medium，每日06:00布里斯班。CLI运行没有注册为automation运行，last_run_at仍为空，不伪报定时器已触发。详细记录保存在scheduler的任务定义目录README。


### 2026-12-05 Topics-only与独立Rubric排名

Owner明确06:00只生成topics、不制作内容；07:00即采集计划时间一小时后，单独调用新的landrealestate-topics-rubric Skill按爆款潜力、吸引力、人群、传播性、公司适配、事实准备与时效评分排序。定义使用0–5锚点及总和100的权重，事实／适配条件不可被高总分抵消，计算脚本核对输入SHA并确定各队列。

Codex保留automation-3作为06:00采集，新增topics作为07:00排名；均固定Sol 6.1 Medium。排名写入scheduler/priorities的日期JSON与Markdown，两阶段均自动上传main及同步必要父指针，不逐次批准，不触发CI/CD或制作发布内容。当日已有news报告已移除旧营销标题、钩子与评分，改为稳定ID的topics-only格式；历史完整测试记录仅代表当时输出规范，不代替最新范围。


### 2026-12-05 08:00多媒体内容制作

Owner新增08:00任务，按最高有效priority制作公众号中文、网站中英文及小红书中文笔记；先MD，再完成配图与HTML。新增六个共享项目Skills，分别维护编排、公众号、网站双语、小红书、编辑配图与去AI味。官方参考及访问缺口保存在编排Skill的references，不把未读取的平台规则或编辑建议当官方硬限制。

Codex任务automation-4已启用，每日08:00布里斯班，Sol 6.1 Medium。内置image_gen按需要使用，不静默改走计费API；产物保存在scheduler/content日期topic目录。本阶段沿用流程自动main上传与必要父指针同步授权，不直接发布媒体、写CMS、触发CI/CD或部署。

导出工具已验证四份稿件到五个HTML（含微信fragment）、真实本地图片SHA、raw HTML拒绝与不实complete状态拒绝；实际查看1280px桌面和390px手机布局，图片全部加载且无横向溢出。本次是工具与布局检查，不是08:00首次文章包生成或实际平台发布验收；当前尚无正式content文章包。
