# Project Takeover · 项目接管与深度改进

[English](README.md) · [v1.1.0 发布页](https://github.com/Yocaihua8/project-takeover/releases/tag/v1.1.0) · [案例](examples/README.md)

把已有项目交给新模型，先核对上一轮结论，再改进实际成果。通用版适用于市场调研、业务流程、数据报告、课程、软件及混合项目。

| 下载 v1.1.0 | 适用场景 |
|---|---|
| [Codex Skill 压缩包](https://github.com/Yocaihua8/project-takeover/releases/download/v1.1.0/project-takeover.zip) | 本机安装一次，在不同项目里反复调用。 |
| [完整中文 Prompt](https://github.com/Yocaihua8/project-takeover/releases/download/v1.1.0/project-takeover.zh-CN.md) · [Full English prompt](https://github.com/Yocaihua8/project-takeover/releases/download/v1.1.0/project-takeover.md) | 选一个文件上传或粘贴给新模型，无需安装。 |
| [SHA-256 校验值](https://github.com/Yocaihua8/project-takeover/releases/download/v1.1.0/SHA256SUMS.txt) | 校验上面三个下载文件。 |

## 直接使用完整 Prompt，无需安装 Skill

1. 选[中文版](prompts/project-takeover.zh-CN.md)或[英文版](prompts/project-takeover.md)。从上表下载对应的 Markdown 文件，也可以打开仓库里的文件，选择 Raw 后复制全文。
2. 在新模型的对话中上传文件或粘贴全文，同时附上实际材料，或打开目标工作区。只发提示词不会让模型获得本地文件访问权限。
3. **在同一条消息里**补充要接管什么、允许改哪些内容、如何验收。可以直接改用下面的例子。此方式无需输入 `$project-takeover`。

```text
按附件中的完整 Prompt 执行。请接管我提供的渠道调研报告和销售明细。
下季度只能试一个渠道。请扣除退款和获客成本，重新计算各渠道的实际贡献。
交付修订后的对比表和推荐结论，说明成本变化到什么程度会改变推荐。
禁止联网，保留原件，缺失的数字请明确标出。
```

**只想先看问题**，加上“只读审计，不修改任何文件。按影响列出问题和证据”。换模型续做时，附上已确认的决定、遗留问题和当前版本。模型无法运行测试或直接修改文件时，可要求交付可替换的正文或补丁，并列出待验证步骤。

## 安装或升级 Codex Skill

将 ZIP 解压到 `~/.codex/skills/`，自定义了 `CODEX_HOME` 时使用其下的 `skills/`。确认路径以 `project-takeover/SKILL.md` 结尾，旁边有 `agents/` 和 `references/`。升级前保留自己的修改，再整体替换旧版文件夹，避免多套一层同名目录。

在 Codex 中打开目标项目并新建对话。**完整接管默认可以修改本地交付物**。目标明确时，直接发送下面这条消息。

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
