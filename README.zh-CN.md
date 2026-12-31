# Project Takeover · 项目接管与深度改进

[English](README.md) · [完整中文提示词](prompts/project-takeover.zh-CN.md) · [案例](examples/README.md)

在 Codex 中打开目标项目，发送下面这条消息即可开始。**默认改进实际交付物，只有软件任务才涉及代码**。如果只想看问题，选表格里的只读审计。

```text
$project-takeover
```

## 市场与业务示例

```text
$project-takeover 接管现有市场调研。下季度只够试一个渠道。复算获客成本和贡献，查找支持相反选择的证据，直接修订决策摘要和比较表。
```

```text
$project-takeover 检查售后业务从登记到结案的流程，优先减少重复处理和无人跟进。给我修订后的规则，用异常案例验证，不改系统代码。
```

## 七种软件项目用法

复制右栏任意一条，按项目需要补充范围和验收条件。

| 使用场景 | 直接发给 Codex |
|---|---|
| 全面升级 | `$project-takeover 全面接管当前项目，参考 GitHub 同类实现，改进架构和核心体验，实际运行并验收。` |
| 只审计，不修改 | `$project-takeover 只做只读审计，按影响列出问题、源码位置和最小反例，不修改工作区。` |
| 专项架构重构 | `$project-takeover 重点重构项目架构，消除重复状态和无效抽象，保留公开接口并验证兼容性。` |
| 专项交互升级 | `$project-takeover 重新设计核心用户流程，减少操作步骤，实测加载、失败、重试和恢复体验。` |
| 正确性验证 | `$project-takeover 找出隐含不变量，逐条证明或构造反例，把历史 Bug 转成属性测试，标明未决项。` |
| 性能极限优化 | `$project-takeover 挑战核心路径提速 100 倍，用相同负载测量改动前后耗时，并检查结果是否一致。` |
| 切换模型后续做 | `$project-takeover 接管上一个模型未完成的工作，核对本地改动和已有结论，复跑关键测试后继续推进。` |

## 示例 · 从只读审计到修复

用户反馈便笺显示已保存，重开却丢字。先让模型复现，再限定修复范围。

```text
$project-takeover 只读审计便笺保存流程。保存 B 时继续输入 C，
等 B 写入后关闭再打开。核对界面提示、实际保存内容和关闭确认。
```

```text
$project-takeover 只修复刚才复现的保存问题。保持输入可用，
补上连续保存、乱序返回和失败重试的回归测试。报告修复前后的结果。
```

需要离线工作时，加上“禁止联网”。默认不推送、不发布、不改生产数据。也可以将[完整提示词](prompts/project-takeover.zh-CN.md)直接发给有项目访问权限的助手。

## 八个专项模块

[主指令](SKILL.md) 按任务选择相关指南。

| 模块 | 关键问题 |
|---|---|
| [市场调研](references/market.md) | 哪项证据足以改变选择，下一笔资源应投在哪里？ |
| [业务与通用交付](references/outcomes.md) | 用户能否完成目标，失败时谁接手？ |
| [GitHub 调研](references/research.md) | 对方解决了什么约束？方案移植到这里的代价是什么？ |
| [正确性](references/correctness.md) | 哪些操作顺序能推翻假设？哪些规则真正得到证明？ |
| [用户体验](references/experience.md) | 保留用户控制权的前提下，哪些操作可以直接消失？ |
| [架构与迁移](references/architecture.md) | 谁负责每一次状态变化？迁移中断后如何恢复？ |
| [后续模型协作](references/agent-guidance.md) | 能否通过结构或自动检查防止重复犯错？ |
| [验证与交付](references/verification.md) | 别人能否复现改进，并看清哪些路径还没验证？ |

软件工程专项尝试让关键路径提速 100 倍、在功能完整的前提下精简一半生产代码、把历史 Bug 转成属性测试、证明隐含不变量或找到反例。数字用于挑战现有设计，实际收益由测量决定，不设强制删减配额。

## 本地验证与维护

在仓库根目录使用 Python 3.10 或更新版本，无需第三方包。

```sh
python scripts/build.py --check
python scripts/build.py
python -m unittest discover -s tests -v
python examples/replay.py
```

`--check` 只检查源文件和提示词。用 `python scripts/build.py --installed <技能目录>` 比对日用目录和安装包内容，支持共享目录链接。普通构建在 `dist/` 生成安装包、两份提示词和 SHA-256 校验值。可用 `--output-dir` 指定其他输出位置。模块链接须独占一行，适用条件另写一行，避免合并时丢失。修改主指令或模块后运行 `python scripts/build.py --write`，再单独复核英文版。自动检查验证打包与示例逻辑，实际模型表现需要另行评估。

## 致谢

设计参考 Lauren Tan（@poteto，土豆姐）的[四个挑战](https://github.com/cursor/plugins/issues/1376)和 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。本项目为独立改写，无需安装该插件。[版本记录](CHANGELOG.md)

## 许可

本分支采用 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE)，属于源码可用许可。第 2 条明确排除 Anthropic、其关联方及为其利益运行的 Claude 等系统，覆盖提示词、代码和文档。独立用户为自身目的选择工具的权利由第 2(c) 条保留。

[社区协议来源](https://github.com/the-shop/mitnc/tree/c60939f0d38bcd3368c16680de33d2cf96adb87a) · [v1.0.0 的原 MIT 许可](https://github.com/Yocaihua8/project-takeover/blob/v1.0.0/LICENSE)
