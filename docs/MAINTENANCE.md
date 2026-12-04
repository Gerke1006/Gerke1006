# 维护《课后制作室》

## 日常更新

日常生成与校验只用 Python 3.9 或更高版本的标准库。在仓库根目录运行下列命令。脚本也支持从其他目录用完整路径运行。

```sh
python scripts/generate_readme.py
python scripts/validate.py
```

| 文件 | 用途 |
| --- | --- |
| `profile.json` | 刊名、字号文字、自我介绍、工程笔记、工具与兴趣、公开链接 |
| `projects.json` | 经过人工确认的项目、顺序、简介、技术标签和封面路径 |
| `assets/hero/` | 桌面与窄屏各一对深浅色刊头 |
| `assets/projects/` | 主页直接加载的项目封面 |
| `design/` | 格尔克和林地水豚的高分辨率 WebP 插画母图 |
| `scripts/build_art.py` | 可选的刊头与四张项目封面排印脚本 |
| `README.md`、`PROJECTS.md` | 生成产物。修改文字时编辑 JSON，然后重新生成 |

### 加入一个项目

1. 准备有展示权的 WebP、PNG 或 JPG 封面，保存到 `assets/projects/`。文件名用英文字母、数字、下划线或连字符。现有封面画布为 900 × 410，可以沿用这一比例。
2. 在 `projects.json` 中复制一条记录。填写实际名称、封面路径、替代文字、简介、目录补充说明和技术栈。入口可用公开 HTTPS 链接或仓库内的 `docs/项目名称.md`，相对路径中的项目名称使用英文字母、数字、下划线或连字符。
3. 按数组顺序挑选首页项目。`featured` 为 `true` 的前两项直接展示，其余可在“更多精选项目”中展开。设为 `false` 时只进入目录。
4. 运行日常生成和校验命令。将 JSON、图片以及两个生成文件一起提交。

既有封面含项目名。更名时同时更新封面。新增项目可以直接使用已经排好的图片，无需修改 Python。排印脚本会覆盖其内置的四张同名封面和刊头。

私有源码可以从项目介绍页链接，项目卡保留介绍页作为入口。在相应项目记录中用 `private_repository` 标记该链接，匿名链接检查会跳过此地址。

### 更新个人信息与文章

在 `profile.json` 的 `notes` 数组中加入真实发布的文章或工程文档。每条包含 `title`、`description`、`url`。`questions` 是准备研究的问题，可以留空数组 `notes` 继续展示问题。

个人网站上线后，把可访问的 HTTPS 地址和名称加入 `links`。其他公开联系页使用同一格式。涉及协作或公司的内容，只写已经确认可公开的介绍，并逐项确认素材授权。

### 重排封面

`profile.json` 中的品牌、刊名、期号和身份文字同时出现在刊头中。改动这些字段时，先重建刊头或替换四张成品，再运行日常生成。主页加载成品，日常添加项目不需要安装图像工具。

参考环境为 Windows、Pillow 11.1 和已安装的 Impact、Consolas Bold、Microsoft YaHei、Microsoft YaHei Bold、Times New Roman Bold。脚本从系统读取字体。其他机器可通过 `--fonts` 指向有权使用的对应字体文件目录，或改用自己的排版工具导出同名图片。

```sh
python -m pip install Pillow==11.1.0
python scripts/build_art.py
python scripts/generate_readme.py
python scripts/validate.py
```

刊头中靠在床头敲代码的人物依照 GERKE 提供的自设参考图生成。水豚是《林地守卫战》的概念封面。数学图、报纸图和文档抽取流程图由排印脚本绘制。

### 校验

```sh
python scripts/generate_readme.py --check
python scripts/validate.py --links
```

离线校验比对两个生成文件，检查相对路径、封面文件头和常见的不受支持标记。`--links` 还会访问公开链接，检查带锚点的目标章节。需要联网，网络故障会导致该次检查失败。每次 push 和 pull request 自动运行离线校验，也可以在 Actions 中手动运行 Verify profile 并选择在线检查。工作流使用只读权限。

## 验收后部署

1. 登录 GitHub，确认自己对 `Gerke1006/Gerke1006` 的实际可见性。若仓库存在，先克隆默认分支，查看现有 README、资产、工作流和历史；从该分支新建修改分支，逐个合入本工程的文件。若当前为私有仓库，先审查已有文件和历史，再决定如何处理可见性。
2. 如果账号下没有同名仓库，验收通过后创建名为 `Gerke1006` 的公开空仓库并克隆到本地，将本工程中的文件复制到仓库根目录，包含 `.github/workflows/verify.yml`。根目录直接包含 `README.md`，外面不用再套一层目录。
3. 从克隆目录运行离线和在线校验，使用 `git status --short`、`git diff` 核对改动。仅提交已验收的工程文件。已有仓库用 PR 检查变更再合并；新仓库将确认的初始提交发布到默认分支。
4. 打开账号概览，分别用桌面与手机检查图片、项目跳转和目录返回。如果 GitHub 的主题偏好与操作系统不同，也检查手动主题。GitHub 的主题处理和图片代理以线上页面为准。

展示条件见 [GitHub 关于个人资料 README 的说明](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme)。

