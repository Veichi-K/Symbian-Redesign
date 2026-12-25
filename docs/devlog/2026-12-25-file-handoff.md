# From the file list to the viewer and back

## 从文件列表打开文档并返回

2026-12-25 · [Measurements](../../results/README.md) · [中文实测目录](../../results/README.zh-CN.md) · [Earlier work / 前次实验](2026-12-25-document-sessions.md)

In a QEMU session with 60 injected touches, the file browser sent the 13-character argument “name BETA.TXT” to a separate viewer. The viewer found one match among six entries, displayed 19 text units from 38 bytes and opened a second, 24-byte document. On return, the browser still highlighted the original file on the first page.

在一次包含 60 次注入触摸的 QEMU 会话中，文件浏览器向独立查看器传入 13 个字符的参数“name BETA.TXT”。查看器在六个条目中找到唯一匹配项，从 38 字节中读出 19 个文本单元，又打开一份 24 字节的文档。返回时浏览器仍选中第一页的原文件。

### How we checked / 核验方法

Two viewer sessions reused the same sequence numbers. The check compares four ordered records against both the session identity and the full request number. This caught a changed owner that a length-only correction missed. The corrected check rejected all ten altered recordings. Two separate worker experiments covered normal exits. Timeout recovery is still open.

两次查看器会话复用了相同序号。核验按顺序检查四条记录，每条同时核对所属代次与完整请求序号。仅更正参数长度会漏掉一次所有者错误。补全检查后，十份变异记录均被拒绝。另两次工作进程实验只覆盖正常退出，超时恢复尚待验证。

### Settings in one boot / 同次启动的配置读回

In a separate run on a disposable writable copy, one process changed a test value from 17 to 29. A second process with the same identity read 29 without writing. A third process with a different identity received error −46 on read and its output stayed unchanged. The disk check returned zero but flagged a dirty volume and stale free-space information. Orderly shutdown and persistence after restart remain unverified.

另一次运行使用独立的临时可写副本。一个进程将测试值从 17 改到 29。同身份的第二个进程没有写入就读到 29。不同身份的第三个进程读取时收到错误 −46，输出未变。磁盘检查返回零，但卷仍有脏标记，剩余空间记录过期。有序关机和重启后读回仍待验证。

The tables cover eight runs, 38 program starts and 17 distinct reproducible programs on the [existing NeoSymbian platform](../upstream/UPSTREAMS.lock.tsv). Five incomplete recordings and an earlier build that reused an application identifier are excluded. The experiments use controlled inputs.

表格覆盖八次运行、38 次程序启动和 17 个可复编程序，沿用已登记的 NeoSymbian 平台与工具。五次未走完的记录和一版复用应用标识的早期实验未计入。结果限于受控输入。
