# 更新日志

## 2026-12-09 12:23 +08

- 改了什么：使用流程新增两节——「桥接应答但项目不对」的排查与改端口重连步骤、「世界分区地形完整尺寸」的测量步骤；工具对照表填入 `editor_state` 与 `execute_python` 两条真实运行确认的记录；经验日志新增三条（连错编辑器、语句模式输出为空、已加载代理不等于整块地形）；两份 README 各补一条功能和一行触发示例。
- 为何：一次真实运行里机器同时开着两个编辑器，桥接连到了先启动的那个；语句模式 Python 输出捕获为空；世界分区地形只加载了局部窗口，按已加载代理算出的分辨率偏小。三个问题都当场验证并确认了绕法。
- 涉及：`references/usage.md`、`references/tool-map.md`、`references/cross-reference.md`、`memory/pitfalls.md`、`README.md`、`README-EN.md`、`DEVLOG.md`。

## 2026-12-07 15:40 +08

- 改了什么：新建桥接工具技能。索引页只做路由；`references/` 下有使用流程、工具对照表槽位、更新机制、关联记录。
- 为何：用户选的第一批工具包含 Unreal 编辑器桥接。这台机器上桥接服务已配置但当时没有运行，工具清单无法事先写死，所以流程里规定只认桥接当场公布的清单，对照表留空由真实运行填写。
- 涉及：`SKILL.md`、`references/` 下四个文件、`examples/case-index.md`、`memory/pitfalls.md`、`README.md`、`README-EN.md`、`kind.txt`。
