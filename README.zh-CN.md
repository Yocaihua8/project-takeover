# Project Takeover · 旧项目接管与深度重构

[English](README.md) · [下载 v1.0.0](https://github.com/Yocaihua8/project-takeover/releases/download/v1.0.0/project-takeover.zip) · [完整中文提示词](prompts/project-takeover.zh-CN.md) · [MIT 许可证](LICENSE)

当你把上一代模型或团队留下的项目交给新模型时，用这个 Codex Skill 帮它核对用户真正依赖的行为，复现故障，实施重构，并用实际结果验收。

**一个“已保存”就能说明问题。** 用户保存了 B，在等待时继续输入 C。B 写入成功后，界面却把 C 标为已保存。模型需要控制请求完成顺序，关闭再打开便笺，检查实际留下的内容。[查看三个可复现实例](examples/README.md)。

## 安装与调用

下载 [Skill 压缩包](https://github.com/Yocaihua8/project-takeover/releases/download/v1.0.0/project-takeover.zip)，把里面的 `project-takeover` 文件夹解压到 `$CODEX_HOME/skills`，默认位置为 `~/.codex/skills`。确认文件路径以 `skills/project-takeover/SKILL.md` 结尾。已有同名版本时先核对本地修改，避免覆盖。首次安装也可直接使用 Git。

**PowerShell**

```powershell
$root = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }
git clone --depth 1 --branch v1.0.0 https://github.com/Yocaihua8/project-takeover.git (Join-Path $root 'skills/project-takeover')
```

**macOS / Linux**

```sh
git clone --depth 1 --branch v1.0.0 https://github.com/Yocaihua8/project-takeover.git "${CODEX_HOME:-$HOME/.codex}/skills/project-takeover"
```

在目标项目开启新的 Codex 会话。默认会修改本地代码。希望先看问题时，明确要求只读审计。

```text
$project-takeover 只做只读审计。重点检查保存时丢失内容的问题。
给出最小反例和源码位置，保持原工作区不变。
```

```text
$project-takeover 全面接管当前项目，研究 GitHub 上的同类项目，
实际改进架构和核心交互，保留公开接口，完成本地验证并报告未解决的问题。
```

无需安装也能使用。把[中文独立版](prompts/project-takeover.zh-CN.md)或[英文独立版](prompts/project-takeover.md)交给 Cursor 等编程工具。中文版本内联六个模块，英文版本按同一流程独立编写。实际修改与测试需要模型具备相应的项目访问权限和执行工具。

## 按需要限定范围

| 你想做什么 | 调用方式与预期结果 |
|---|---|
| 全面接管 | 直接使用 `$project-takeover`，从基线、调研、实施一直做到回归和实测 |
| 只读审计 | 加上“只审计”，按影响排序，给出可达反例，不写入原工作区 |
| 专项优化 | 指定一个模块，只改限定范围，复核相关调用方和边界 |
| 换模型续做 | 加上“接着上次进度”，对照现有文件复查旧结论，保护未提交的工作 |

默认不授权推送、发布、部署或修改生产数据。要求“离线完成”时，模型应标明缺失的外部证据和未执行的检查。

## 六个专项模块

[主指令](SKILL.md) 按任务选择相关指南。

| 模块 | 关键问题 |
|---|---|
| [GitHub 调研](references/research.md) | 对方解决了什么约束？方案移植到这里的代价是什么？ |
| [正确性](references/correctness.md) | 哪些操作顺序能推翻假设？哪些规则真正得到证明？ |
| [用户体验](references/experience.md) | 保留用户控制权的前提下，哪些操作可以直接消失？ |
| [架构与迁移](references/architecture.md) | 谁负责每一次状态变化？迁移中断后如何恢复？ |
| [后续模型协作](references/agent-guidance.md) | 能否通过结构或自动检查防止重复犯错？ |
| [验证与交付](references/verification.md) | 别人能否复现改进，并看清哪些路径还没验证？ |

尝试让关键路径提速 100 倍、在功能完整的前提下精简一半生产代码、把历史 Bug 转成属性测试、证明隐含不变量或找到反例。数字用于挑战现有设计，实际收益由测量决定，不设强制删减配额。

## 本地验证与维护

在仓库根目录使用 Python 3.10 或更新版本，无需第三方包。

```sh
python scripts/build.py
python -m unittest discover -s tests -v
python examples/replay.py
```

构建脚本会检查本地 Markdown 链接和中文提示词一致性，并在 `dist/` 生成安装包、两份提示词和 SHA-256 校验值。修改主指令或模块后运行 `python scripts/build.py --write`，再单独复核英文版。自动检查验证打包与示例逻辑，实际模型表现需要另行评估。

## 致谢

设计参考 Lauren Tan（@poteto，土豆姐）的[四个挑战](https://github.com/cursor/plugins/issues/1376)和 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。本项目为独立改写，无需安装该插件。[版本记录](CHANGELOG.md) · [MIT 许可证](LICENSE)
