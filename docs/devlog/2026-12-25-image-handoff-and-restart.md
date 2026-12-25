# What survives a new emulator process?

## 新模拟器进程能读到上次的设置吗？

2026-12-25 · [Measurements](../../results/README.md) · [中文实测目录](../../results/README.zh-CN.md) · [Earlier single-boot study / 前次同启动实验](2026-12-25-file-handoff.md)

An application changed a setting from 17 to 29 on a disposable copy. A second process read 29. After the host ended the emulator with QMP quit, we started a new emulator process on the same copy. It read 29. A separate copy of the original disk still yielded 17.

应用在临时副本中把配置从 17 改为 29，另一个进程随即读到 29。宿主用 QMP quit 正常结束模拟器后，新启动的模拟器进程从同一副本读到 29。用初始磁盘另取一份独立副本，对照读数为 17。

| Boot / 启动 | Input / 初始状态 | Read / 读数 | Block writes / 块写入次数 |
|---|---|---:|---:|
| A | Fresh copy / 新副本 | 17 → 29 | 49 |
| B | A after exit / A 退出后的同一盘 | 29 | 4 |
| C | Independent copy / 初始独立副本 | 17 | 41 |

The readers in B and C never requested a change. System initialization can still write. The table identifies each raw disk **before** its boot. B starts from A’s final bytes. This experiment leaves guest unmount order, storage flush guarantees and sudden power loss open.

B、C 的应用均未请求更改配置，系统初始化仍可能写入。测量表记录的是每次启动前的原始磁盘摘要，B 使用 A 退出后的字节。客体卸载顺序、刷盘保证和突然断电的影响仍未验证。

### Same touches, different kernel / 相同触摸序列下的内核对照

Two read-only sessions used the same disk and 11 touches to open valid and corrupt images. The input-enabled kernel recorded 61 failed writes. With the read-only block handling included, the count fell to zero. Neither session recorded a successful write. The embedded ROM matched byte for byte. The comparison applies to this workload.

两次只读会话在同一磁盘上用 11 次触摸打开有效图和损坏图。带输入支持的内核记录了 61 次失败写入，合入只读块设备处理后降为零。两次成功写入均为零，内嵌 ROM 字节一致。结论限于本组负载。

### Opening and returning / 打开与返回

The browser kept two filenames distinct even when their bytes matched. In a separate run a document viewer found the selected file among six entries. Another experiment launched an image receiver directly. It decoded five fixtures with 887 pixels in total. We compared decoded RGB digests with reference data and sampled the display. Integration of that receiver with the new parent application still needs a guest run.

即使文件内容相同，浏览器也能区分两个文件名。另一组实验中，文档查看器从六项中找到指定文件。直接启动的图像接收端解码了五份自造样本，共 887 个像素。复核比较了解码 RGB 摘要与参考数据，并对显示结果抽样。该接收端与新父应用仍需在客体中联调。

### Evidence and limits / 证据和边界

The four tables cover ten observations and 31 starts of ten distinct programs on the [NeoSymbian platform](../upstream/UPSTREAMS.lock.tsv). We checked program bytes, serial traces and applicable monitor records. A worker trace originally flagged as partial showed a notification before the wait. Counting completions and waits separately confirmed normal termination only. A zero emulator exit code alone cannot establish application success.

四张表覆盖十组观测、十个程序的 31 次启动。核对了程序字节、串口记录和适用的监控记录。原判部分通过的工作进程记录里，一次通知先于等待到达。分别核对完成与等待次数后，仅确认正常终止。模拟器退出码为零无法单独证明应用成功。
