<!-- Generated from profile.json and projects.json. See docs/MAINTENANCE.md. -->

# 项目目录 · Works Index

[返回个人主页](README.md)

## 项目

### 书阁 Shuge

<a href="docs/SHUGE.md"><picture><img src="assets/projects/shuge.png" width="600" alt="书阁 Shuge。书页上方，月亮从远山升起，一叶帆船驶过湖面。在 Windows 上离线读书、做摘记，把问题留在书页旁，想讨论时再启用 AI 伴读。"></picture></a>

**[书阁 Shuge](docs/SHUGE.md)**　Electron · React · TypeScript · SQLite

在 Windows 上离线读书、做摘记，把问题留在书页旁，想讨论时再启用 AI 伴读。

支持 EPUB、TXT 和 Markdown。可按阅读进度限制发给模型的内容，在发送前核对选段和记忆，再从回答中的引用跳回原文。

### 文章排版助手

<a href="docs/ARTICLE-TYPESETTER.md"><picture><img src="assets/projects/article-typesetter.webp" width="600" alt="文章排版助手。排版后的稿纸和留出互动按钮位置的手机预览。把长文自动排成多张图片，发布前在小红书和抖音模拟界面中逐页检查。"></picture></a>

**[文章排版助手](docs/ARTICLE-TYPESETTER.md)**　JavaScript · Canvas · Noto Serif SC

把长文自动排成多张图片，发布前在小红书和抖音模拟界面中逐页检查。

单个 HTML 文件即可离线使用。支持局部加粗、拖入封面和手动换页，可下载单页 PNG 或整篇 ZIP。

### 文档抽取工作台

<a href="docs/DOCUMENT-ETL.md"><picture><img src="assets/projects/document-etl.webp" width="600" alt="文档抽取工作台。流程图展示 Word 表格经领域知识与字段映射写入 Excel。上传 Word 文档，将表格转为结构化记录，再填进 Excel 模板。"></picture></a>

**[文档抽取工作台](docs/DOCUMENT-ETL.md)**　Python · FastAPI · SQLite · LangGraph

上传 Word 文档，将表格转为结构化记录，再填进 Excel 模板。

同一仓库收录基础实现与知识增强实现。两者共用 FastAPI 工作台，知识增强版增加领域规则、字段语义理解和回放。

### KnowMotion

<a href="https://github.com/Gerke1006/KnowMotion"><picture><img src="assets/projects/knowmotion.webp" width="600" alt="KnowMotion。函数曲线与黎曼矩形。从知识点生成带讲解、中文字幕和数学动画的教学视频。"></picture></a>

**[KnowMotion](https://github.com/Gerke1006/KnowMotion)**　Python · Manim · MiniMax · FFmpeg

从知识点生成带讲解、中文字幕和数学动画的教学视频。

公开样片《微积分的本质》包含割线逼近切线和黎曼矩形累加。

### StudyLoop

<a href="https://github.com/Gerke1006/StudyLoop"><picture><img src="assets/projects/studyloop.webp" width="600" alt="StudyLoop。知识泡泡展示二叉树层序遍历与队列的联系。把课件、笔记和试卷整理成知识泡泡图，查看原文并找出常考且不熟的概念。"></picture></a>

**[StudyLoop](https://github.com/Gerke1006/StudyLoop)**　React · FastAPI · PostgreSQL · LLM

把课件、笔记和试卷整理成知识泡泡图，查看原文并找出常考且不熟的概念。

支持按来源追溯和修正知识关系，按不同试卷统计考点，提供自编样课和 Docker Compose 部署。

### 林地守卫战

<a href="https://github.com/Gerke1006/Qoder_Game"><picture><img src="assets/projects/woodland.webp" width="600" alt="林地守卫战。水豚衔着橘子穿过月下树林。在随机地图中走位、升级，完成五轮生存试炼并迎战首领。"></picture></a>

**[林地守卫战](https://github.com/Gerke1006/Qoder_Game)**　TypeScript · Phaser 3 · Vite

在随机地图中走位、升级，完成五轮生存试炼并迎战首领。

一款提供林地、裂谷和雪原三种环境的 2D Roguelite。

### 每日 AI 事件

<a href="https://github.com/Gerke1006/daily-ai-news"><picture><img src="assets/projects/daily.webp" width="600" alt="每日 AI 事件。叠放的报纸与经纬线地球图。按日归档的 AI 新闻短摘要，每条保留原文入口。"></picture></a>

**[每日 AI 事件](https://github.com/Gerke1006/daily-ai-news)**　Python · Markdown

按日归档的 AI 新闻短摘要，每条保留原文入口。

Python 将按年、月、日保存的 Markdown 日报汇总为仓库索引。

## 知识文档

### Word 表格到 Excel 的可追溯映射

<a href="https://github.com/Gerke1006/engineering-field-notes/blob/main/docs/document-table-mapping.md"><picture><img src="assets/projects/mapping-notes.webp" width="600" alt="Word 表格到 Excel 的可追溯映射。源表与目标表之间的字段映射示意。按合成数据演练合并表头、单位换算、来源定位和对账。"></picture></a>

**[Word 表格到 Excel 的可追溯映射](https://github.com/Gerke1006/engineering-field-notes/blob/main/docs/document-table-mapping.md)**　Word · Excel · ETL

按合成数据演练合并表头、单位换算、来源定位和对账。

文档提供四条输入和预期结果，可用于说明待审记录与重复键检查。

### Manim 微课分镜与渲染验收

<a href="https://github.com/Gerke1006/engineering-field-notes/blob/main/docs/manim-lesson-storyboard.md"><picture><img src="assets/projects/manim-notes.webp" width="600" alt="Manim 微课分镜与渲染验收。三个关键画面和黎曼矩形的细分过程。用 45 秒黎曼和例子演练学习目标、数值核对和低清预渲染。"></picture></a>

**[Manim 微课分镜与渲染验收](https://github.com/Gerke1006/engineering-field-notes/blob/main/docs/manim-lesson-storyboard.md)**　Manim · 分镜 · 渲染

用 45 秒黎曼和例子演练学习目标、数值核对和低清预渲染。

包括分镜表、可直接执行的数值核对代码和看片验收点。

## Skills

### 表格映射审查 Skill

<a href="https://github.com/Gerke1006/gerke-agent-skills/tree/main/skills/table-mapping-review"><picture><img src="assets/projects/mapping-skill.webp" width="600" alt="表格映射审查 Skill。表格映射和字段核对流程。为 Word、Excel、CSV 建立可追溯映射，并检查结果数据的主键、空值和来源。"></picture></a>

**[表格映射审查 Skill](https://github.com/Gerke1006/gerke-agent-skills/tree/main/skills/table-mapping-review)**　Agent Skills · CSV · Python

为 Word、Excel、CSV 建立可追溯映射，并检查结果数据的主键、空值和来源。

附标准库 Python CSV 检查脚本和合成数据。

### Manim 动画分镜 Skill

<a href="https://github.com/Gerke1006/gerke-agent-skills/tree/main/skills/manim-lesson-plan"><picture><img src="assets/projects/manim-skill.webp" width="600" alt="Manim 动画分镜 Skill。动画状态和字幕时间轴。把一个知识点拆成旁白与关键画面，并检查字幕时间轴。"></picture></a>

**[Manim 动画分镜 Skill](https://github.com/Gerke1006/gerke-agent-skills/tree/main/skills/manim-lesson-plan)**　Agent Skills · Manim · SRT

把一个知识点拆成旁白与关键画面，并检查字幕时间轴。

附 JSON 样例、重叠检查和 SRT 导出脚本。
