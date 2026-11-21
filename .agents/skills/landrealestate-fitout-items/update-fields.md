# 更新字段与批量格式

## 支持字段

批量表格可用以下列，也接受明确的中文列名。无须每批提供所有字段。

| 范围 | 字段 |
| --- | --- |
| 身份和文本 | item_id, title, description, notes |
| 图片 | image, image_alt, image_source |
| 供应商及网页 | supplier_id, reference_url, reference_type |
| 价格 | material_cost, labour_cost, other_cost, sales_price, currency, unit, gst, scope, effective_from, source |

空列或未提及字段保留现值。只有明确说删除或清空才删除。成本组成有不同单位或税口径时分别存，不能累加成一个报价单价。

## 本机价格结构

- 根键 schema_version 为 1，以 items 下的分项 ID 为索引。每项有 cost、sales 和 history。成本与销售价独立更新，未给销售价为空。
- cost.components 保留已报的 material、labour、other，打包成本可以用 total，勿与组件重复加总。不同计价基础则用 cost.lines，各行标明 component、amount、currency、unit、gst、scope 与 source。
- sales.amount 保存确认的销售定价。两类价格各自保留 currency、unit、gst、scope、effective_from、supplier_id、source、recorded_on、status 和必要备注。GST 用 inclusive、exclusive、not_applicable 或空值。金额用十进制字符串，日期用 ISO 日期。
- 有金额但单位、税、范围或日期不明时按原数保存并标 basis_pending。不把记录日期作为生效日，也不把报价中的金额自动当作每平方米或每件。正式对外使用前统一单位、范围、时点、税与责任。
- 修改金额或口径时将被替代字段及原来源记入 history，保留 field、previous、replaced_on 和替代依据。同值重放不重复追加。批量验证后一次写入本机 JSON 并重新读取，保留受限权限。报价附件和内部供应商商业条款保存受控位置。
