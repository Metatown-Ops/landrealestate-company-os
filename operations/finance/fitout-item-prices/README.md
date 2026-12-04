# 装修分项价格台账

按[装修分项编号](../../../knowledge/commercial-fitout/items/README.md)记录材料、人工和其他内部成本，以及对外销售价。实际金额保存在本机 prices.local.json，由 Git 排除。对外报价只取已确认且适用于该项目的销售口径。

| 文件或入口 | 用途 |
| --- | --- |
| [.gitignore](.gitignore) | 排除本机价格资料 |
| prices.local.json | 本机价格记录和逐项历史，金额为十进制字符串 |
| [字段与批量格式](../../../knowledge/skills/landrealestate-fitout-items/update-fields.md) | 价格结构、缺省字段、历史和批量处理 |

记录币种、计价单位、GST 口径、范围、生效日、供应商及来源。缺少口径的已报金额仍保留，在补齐计价要素后才作为正式单位成本或销售报价使用。
