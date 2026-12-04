# 文档抽取工作台 · Document ETL Workbench

一个 Word 表格抽取与 Excel 模板填充产品。它用 FastAPI 提供网页入口，支持分阶段运行预处理与填表，并查看转换结果。

- **基础实现** 将 Word 表格读取为统一记录，以 SQLite 暂存，再按字段映射填充 Excel。
- **知识增强实现** 沿用同一网页流程，引入可配置的领域规则和提示模板，并提供转换回放。

**技术栈**　Python · FastAPI · SQLite · python-docx · openpyxl · LangGraph

[项目源码仓库（需访问权限）](https://github.com/Gerke1006/document-etl-workbench) · [返回项目目录](../PROJECTS.md)

