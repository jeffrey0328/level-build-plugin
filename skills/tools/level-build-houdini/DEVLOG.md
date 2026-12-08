# 更新日志

## 2026-12-08 14:37 +08

- 改了什么：补齐「材质层权重」一节（UV 域烘连续权重、四层编码进线性 RGBA 且每像素权重和约等于 1、ID 图取主导层），生成导出参考的读法表和索引页路由、触发描述同步提到材质层权重；中英文 README 各加一条功能和一行用法。
- 为何：用户要求本技能完整包含 use-houdini 的内容，随后删除那个技能，操作 Houdini 不再依赖它。逐文件比对后这是唯一缺失的实质内容，其余文件本技能已等价或为超集。
- 涉及：`SKILL.md`、`references/generate-and-export.md`、`README.md`、`README-EN.md`。关联记录无需改（路由仍按整文件引用，未增删文件或被引用标题）；经验记录两边都为空，无条目可迁移。

## 2026-12-07 15:50 +08

- 改了什么：新建 Houdini 工具技能。索引页只做路由；`references/` 下有生成与导出、读回与交付、更新机制、关联记录。
- 为何：用户选的第一批工具包含 Houdini，并指明参考本机已装的 use-houdini 技能。为了让插件不依赖别的技能，内容改写进插件内，路径来源从那个技能的本地文件改成插件配置。
- 涉及：`SKILL.md`、`references/` 下四个文件、`examples/case-index.md`、`memory/pitfalls.md`、`README.md`、`README-EN.md`、`kind.txt`。
