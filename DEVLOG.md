# 更新日志

## 2026-12-09 12:23 +08

- 改了什么：编辑器桥接技能补入一次真实运行的三条经验和两个流程（连错编辑器的排查与改端口重连、世界分区地形完整尺寸测量），工具对照表填入首批确认记录。插件版本升到 0.1.2。
- 为何：真实运行中桥接连到了先启动的另一个编辑器、语句模式 Python 输出为空、世界分区地形只加载局部窗口导致尺寸量小；三个绕法都当场验证。
- 涉及：`skills/tools/level-build-editor-bridge/` 下 `references/usage.md`、`references/tool-map.md`、`references/cross-reference.md`、`memory/pitfalls.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`package.json`。插件两份 README 无需改动（功能清单未变）。

## 2026-12-08 14:37 +08

- 改了什么：Houdini 工具技能补齐材质层权重烘焙内容，完整覆盖它改写自的 use-houdini 技能；该独立技能随后按用户要求删除（本地目录与远端仓库）。插件版本升到 0.1.1。
- 为何：用户要求操作 Houdini 只走插件内的 level-build-houdini，不再依赖独立的 use-houdini 技能。
- 涉及：`skills/tools/level-build-houdini/` 下 `SKILL.md`、`references/generate-and-export.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`package.json`。

## 2026-12-07 15:55 +08

- 改了什么：新建插件骨架并落第一版内容。插件入口注册自带技能、桥接服务、两个工具和三个命令；自带一个原则技能和三个按功能分类的工具技能（编辑器桥接、无头编辑器、Houdini）；六项检查脚本，每项带违规样本和自检；两份 README、仓库说明、配置模板和装载示例。
- 为何：用户要一个让 AI 搭游戏场景可信的插件，不依赖别的技能、规则或项目说明文件。用户选了工具加命令的强制手段、场景专业标准只留槽位、技能类型为演进。
- 涉及：`package.json`、`src/` 下五个文件、`skills/principles/level-build-principles/`、`skills/tools/` 下三个技能、`scripts/`（`run_checks.py`、`lib.py`、`checks/` 下六个检查、`fixtures/` 下六组样本）、`README.md`、`README-EN.md`、`AGENTS.md`、`local.example.json`、`opencode.example.jsonc`。
