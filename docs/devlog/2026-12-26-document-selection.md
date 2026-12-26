# A file can appear in the list and still be unavailable

## 文件出现在列表里，就能打开吗？

2026-12-26 · [Image sessions / 图像会话](../../results/system-reconstruction/graphics-windowing/selection-2026-12-26.tsv) · [Document sessions / 文档会话](../../results/system-reconstruction/system-ui/selection-2026-12-26.tsv)

The test directory contained six documents. The reader knew how to handle four, including one intentionally malformed text sample. One unsupported name even contained the same bytes as a readable file. The earlier list let a user select that name, but the service rejected the request. File contents alone could not establish support.

测试目录有六个文档，服务只为其中四个名称定义了行为，包括一个预期报告编码错误的样本。旧版界面允许点选一个与可读文件内容相同的别名，服务却拒绝了请求。文件内容相同并不代表两个名称都受支持。

We kept the list order and marked both unavailable entries. In a separate 17-touch run, two documents opened across two pages. Tapping each unavailable entry left the read sequence unchanged. The next supported file opened, and exiting the reader restored the browser's original selection.

新版保留原列表顺序，并标明两个不支持的条目。一次独立的 17 次触摸实测中，先跨两页打开两个文档，再分别点选两个不支持的条目。读取序号保持不变，随后第三个受支持文档正常打开。退出阅读器后，文件浏览器恢复了最初的选择。

| Step / 操作 | Observed result / 观测结果 |
|---|---|
| First page / 第一页 | 19 UTF-16 code units / 19 个 UTF-16 代码单元 |
| Second page / 第二页 | 12 UTF-16 code units / 12 个 UTF-16 代码单元 |
| Unavailable entry on each page / 两页各点选一次不支持项 | 0 additional reads sent / 未新增文档请求 |
| Next supported file / 继续选读 | 38 UTF-16 code units / 38 个 UTF-16 代码单元 |

The tables cover five completed read-only QEMU runs with injected touches and generated fixtures. The two combined runs used different reader builds. The final list change was tested on the document path alone. Two incomplete earlier attempts are excluded from the tables. These measurements do not establish arbitrary file support, bounded cancellation, write durability or input from a physical device.

两表记录五次完成的 QEMU 只读实测，使用自造样本和注入触摸。两次图文联测采用不同的阅读器版本，最后的列表改动单独验了文档路径。另有两次未走完流程的早期尝试，未计入表中。任意文件支持、限时取消、写入耐久性和真机输入仍待验证。
