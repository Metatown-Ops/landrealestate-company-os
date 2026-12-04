# 共享 Skills SOT 迁移与核对记录

记录日期：2026-12-05。来源：Owner 当前任务要求将根仓库／meta repo 的项目级 Skills 统一放进公司共享 knowledge 仓库，补齐两边规则，并建立单独流程 Skill。

## 实际调整

- 唯一正文从 Company OS 的 `.agents/skills/` 迁到独立 knowledge 仓库的 `skills/`。原有 25 个 Skills 的 54 个文件全部保留，新建 `landrealestate-skills-sot` 后共 26 个。
- Company OS `.agents/skills -> ../knowledge/skills`，Knowledge `.agents/skills -> ../skills`。两处只是目录链接；没有安装用户级副本，没有复制 CRM 或财务记录。
- 更新两仓库 AGENTS.md、CLAUDE.md、README 和受影响的业务索引。知识库分项重新链接到库内专业 Skills。
- 修正 Skill 搬迁后的资料链接和业务根定位；单独 knowledge checkout 不会被当成 Company OS，真实客户、价格与项目数据继续留在获授权的业务目录。
- 统一维护过程见 [Skills SOT 流程](../../knowledge/workflows/skills-sot.md)，执行入口见 [landrealestate-skills-sot](../../knowledge/skills/landrealestate-skills-sot/SKILL.md)。本记录只记录本次变动，不维护第二套流程正文。

## 已执行核对

1. 开始时两个仓库均在 main、工作区干净，并各 fetch 一次确认与 origin/main 同步。
2. 原有 54 个 Skill 文件均能在唯一目录找到；26 个 Skills 的 frontmatter 校验通过。
3. SOT 检查通过：26 个正文、935 个知识库本地链接、发现入口和各资料目录 README；修改过的根仓库 Markdown 链接可解析。
4. 在工作区外临时复制当前知识库快照，验证单独 knowledge 使用、meta 引用，以及新增 Skill 后从两边入口读取同一物理文件；从主仓库入口更新时正文只有一份。
5. 临时构造断链、规范目录外的 Skill 正文及实体发现目录，检查脚本均返回失败。校验不联网、不改文件、不提交、不启动 CI；临时验证副本已随检查完成删除。

## Git 同步记录

初次交付时仅本地修改，两个仓库未提交或推送。随后 Owner 在当前任务明确要求 `push`，授权提交并推送本次 SOT 变更；不包含部署授权。

已先提交并推送 knowledge main，远端回读确认为 `ca4c8e6f2afa73e6f0e468bd24cc9bf5b9bc1d4d`。Company OS 的 knowledge gitlink 同步到该已上传提交，本记录随根仓库规则、入口和索引一起提交推送。最终主仓库 SHA 与两仓库状态由完成回复中的远端回读结果确认。

推送前核实：knowledge 无 Actions workflow，Company OS 仅有手动 workflow_dispatch 部署流程；两仓库均无已启用本地 Git hooks。提交信息包含 `[skip ci]`，不启动或派发任何 CI/CD。

本轮未触发 CI，未部署，无临时 Git worktree。验证的是文件布局、入口和校验行为，没有将当前客户端缓存的 Skill 清单刷新或模型自动调用宣称为已验收。此任务为内部仓库流程调整，无产品 UI 或新增成果 Demo。
