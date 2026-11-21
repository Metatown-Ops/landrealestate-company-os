# 整份装修 PDF 自动算量 Skill

入口为 [SKILL.md](SKILL.md)。在 LandREA 会话上传装修设计 PDF 或提供可访问的 PDF 路径后自动触发，也可显式调用 `$landrealestate-fitout-pdf-workflow`。自动调用[图纸算量 Skill](../landrealestate-fitout-takeoff/SKILL.md)，优先使用项目已有的 OpenTakeoff MCP。

交付逐页覆盖表、逐项工程量明细、分类合计、量图标记及待核尺寸。用户只指定某个视图或工种时沿用该范围。
