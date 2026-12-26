# From a damaged image to a document in one boot

## 同次启动中从损坏图片切换到文档

2026-12-26 · [Service measurements / 服务实测](../../results/system-reconstruction/graphics-windowing/session-2026-12-26.tsv) · [Application measurements / 应用实测](../../results/system-reconstruction/system-ui/session-2026-12-26.tsv) · [Previous study / 前次实验](2026-12-25-image-handoff-and-restart.md)

Can the file browser keep working after a viewer reports an error? In a single QEMU boot we used 15 injected touches to open three files. The same browser process regained focus after each return. It closed all six tracked handles before exiting.

查看器报错后，浏览器还能继续工作吗？在一次 QEMU 启动中，我们注入 15 次触摸，连续打开三个文件。每次返回后，同一个浏览器进程都恢复了焦点，在退出前关闭全部六个受跟踪句柄。

| Step / 操作 | Result / 结果 | Selection on return / 返回后选中项 |
|---|---|---|
| Open damaged bitmap / 打开损坏位图 | Error, zero output pixels / 报错，零输出像素 | BAD.BMP |
| Open valid bitmap / 打开有效位图 | 64 × 64, 53 response frames / 53 个响应帧 | GOOD.BMP |
| Read document / 读取文档 | 28 UTF-8 bytes → 19 UTF-16 code units (38 bytes) / 盘内 28 字节，响应 38 字节 | BETA.TXT |

An earlier attempt used a 16-pixel window offset for the document viewer. The actual offset was 24 pixels. The viewer closed, but the test driver waited for the wrong pointer position and missed the final browser exit. We kept that attempt separate. With the coordinate correction, the same kernel and disk completed the sequence. The monitor recorded 102 reads and zero writes.

前一次尝试将文档窗口原点偏移设为 16 像素，实际偏移为 24 像素。窗口已关闭，测试工具仍在等待错误的指针位置，未能确认浏览器最终退出。该次记录单列。校正坐标后，相同内核和磁盘走完流程，监控记录 102 次读取、零写入。

### What the image service released / 图像服务释放了哪些资源

A separate client sent nine requests. Four conversions succeeded and five requests returned expected errors. Together they produced 4,539 decoded pixels and 65 response frames. The four successful conversions each released an active object, a bitmap, a decoder and a data buffer. Error paths released three more objects. Seven file opens matched seven closes. The monitor and both serial streams were checked against the input hashes and program identities.

独立客户端另发九次请求，四次转换成功，五次返回预期错误，合计解码 4,539 个像素，收到 65 个响应帧。四次成功转换各释放一个活动对象、位图、解码器和数据缓冲区。错误路径另释放三个对象。七次打开文件均有对应关闭。复核将监控记录和两路串口与输入摘要、程序身份逐项对照。

The tables include four read-only runs with 17 program starts across six programs on the [existing NeoSymbian platform](../upstream/UPSTREAMS.lock.tsv). The counts refer to controlled files and observed releases. Long sessions, cancellation during conversion, native host input and filesystem durability need separate evidence.

两张表涵盖四次只读运行，六个程序共启动 17 次。计数限于受控文件与已观察到的释放事件。长时间会话、转换中取消、现代宿主原生输入和文件系统耐久性仍需独立验证。
