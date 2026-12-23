# From character buffers to applications / 从字符缓冲区到应用

Published 2026-12-24 · Observations recorded 2026-12-23 · [Results](../../results/README.md) · [中文结果](../../results/README.zh-CN.md)

## Which code ran? / 运行了哪些程序？

A local Debian ARM64 rebuild reproduced all ten ARM32 E32 program hashes, including three C++ clients linked with Rust objects. The three object hashes also matched. The final ELF files had no named undefined symbols. The emitter reported zero link stubs for each program. This establishes a match to the captured program bytes for these examples.

逐项比较了只读盘内程序、启动标识、命令、两路串口和适用的输入事件。9 组记录均来自虚拟机，无网卡。复核未重复启动客体。表内秒数为采集耗时，宿主退出值只描述采集进程。输入测试与基础探针使用不同内核，不能把本批看作一个已集成系统。

## Three boundaries / 三项边界

1. **Text** · The [character tests](../../results/source-reimplementation/storage-services/integration-2026-12-24.tsv) validate UTF-8 and convert in both directions. The limit of 256 applies separately to bytes or UTF-16 units. The caller supplies stable, aligned, non-overlapping buffers. A host-only round trip also covered embedded zeroes, combining marks and supplementary characters. A single guest file-to-display path remains untested.
2. **Interaction** · In the [held-key test](../../results/system-reconstruction/graphics-windowing/integration-2026-12-24.tsv), an initial check used one blank-cell offset for every glyph. The first clear cells in the 3×5 letters L and R give window coordinates (177,431) and (293,433). Replaying the unchanged recording with these coordinates passed. Changing either point back failed. A [separate launcher](../../results/system-reconstruction/system-ui/integration-2026-12-24.tsv) started a fixed child and regained focus.
3. **Processes** · The [shared-page probe](../../results/source-reimplementation/kernel-foundation/integration-2026-12-24.tsv) used 64 bytes in a 4,096-byte page. It set the remaining 1,008 words to a known pattern, deliberately changed and restored three positions and checked the pattern before launch and after both children exited. Two reads after exit shared the same mapping. This cannot detect every transient write.

三项字符客体测试分别在独立进程中完成。长按记录最初因空白字形坐标不符而失败，修正后仍检查全部颜色、状态和释放事件。启动器只测试了固定子程序。共享页的初始字节在本次观测中为 0x03，不能依赖其恒定或假设为零。两个队列只传递本地通知。独立消息队列超时回收仍待核实。

## Next experiment / 下一项实验

Read a fixed file through the native file service, convert a complete bounded record into a descriptor and verify the original bytes after conversion back. Exercise one missing file and malformed input before connecting the same path to a registered child app.

下一步优先验证只读文件经描述符和双向转换返回原字节的路径，再通过固定登记的子应用展示可验证的结果。尚未验证真机、持久写入、完整桌面或现代平台原生运行。
