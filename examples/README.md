# Three review exercises · 三个审查练习

Run `python examples/replay.py` for small deterministic models. These checks illustrate the contracts. They do not run a model or benchmark a production system.

运行 `python examples/replay.py` 可复现简化的业务规则。以下案例来自隔离项目演练，脚本只展示关键逻辑，不能代替模型实测。

| Task · 任务 | Counterexample · 反例 | Acceptance · 验收 |
|---|---|---|
| Inventory import · 门店盘点 | Starting at 9, importing an absolute count of 4 twice yields 17 if treated as a delta. 盘点被误当增量。 | Both imports leave 4. A malformed batch must leave the previous snapshot untouched. 重发仍为 4，坏批次零写入。 |
| Save indicator · 保存反馈 | Save B, type C, then let B finish. The UI reports C saved while disk contains B. 写入完成时误报最新文本已保存。 | Only acknowledge the submitted snapshot. Verify by reopening. 只确认实际写入的版本，重开核对。 |
| Calendar · 课表 | An inclusive endpoint charges one minute for an empty slot. Clipping at zero loses pre-term reservations. 空区间多算，负时间预约漏算。 | Compare interval merging with minute enumeration over 3,375 ordered triples. 平移不应改变时长，穷举与逐分钟算法交叉核对。 |

The inventory model rejects invalid counts and duplicate or unknown keys. The save model assumes the store accepts only increasing revisions and failed writes never committed. It checks 384 schedules, including repeated text and reversed completions. A lost acknowledgement after a durable commit needs a separate test.

盘点模型拒绝非法数量、重复键和未知键。保存模型假定存储只接受更高版本，失败代表尚未提交。384 组调度覆盖重复文本和逆序完成。已落盘却丢失应答需另测。

## Try a read-only review · 只读复核

```text
$project-takeover Audit only. Find a reachable failure in the save flow.
Preserve the original tree and show the event ordering, observed state and recovery test.
```

```text
$project-takeover 只读审计保存流程。保留原工作区，给出可达反例、事件顺序、实际状态和恢复测试。
```
