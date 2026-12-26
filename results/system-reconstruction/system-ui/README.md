# System UI and applications

[Results catalogue](../../README.md) · [简体中文](../../README.zh-CN.md)

## Native guest observations · 2026-12-23

The launcher and the focus test used separate processes. The integrated navigation example used one process. These runs do not establish general application compatibility or a complete desktop.

| Scenario | Observed result |
|---|---|
| App discovery | The test launcher started a registered test process and observed exit reason 0. The repository service also logged −39. |
| No touch | Restoration timed out with −33. Both test apps exited voluntarily, each with reason 0. The controller timed out. |
| Focus cycle | Focus IDs 4 → 5 → 4. Five stable samples after restoration. Both test processes exited with reason 0. |
| Status panel | 17 touches, 18 states, 846 pixel samples. C, E and Z enumerated. E returned −20. C reported 0x104 on a host read-only volume. |
| Integrated shell | 36 touches, 37 redraws, 1761 pixel samples, three decodes and two error cases. The initial comparison failed on three dynamic rows. |

[Machine-readable measurements and SHA-256 identities](measurements-2026-12-23.tsv) · [Method and limits](../../../docs/devlog/2026-12-23-native-apps.md) · [License register](../../../LICENSES/LICENSE-GRANTS.md)

Only measurements are published for this review. Programs, patches, system images and raw captures remain outside the release.

## 2026-12-24 · Application lifecycle / 应用生命周期

A launcher started one fixed child, recovered focus and returned to the shell. General application registration remains open.

启动器拉起固定子程序，回收焦点后返回命令行。通用应用注册仍待验证。

[Measurements / 实测表](integration-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-integration.md)

## 2026-12-24 · Registration and documents / 应用注册与文档

A fixed registry launched a child twice. In a separate test, the launcher reopened a valid document after a malformed file. The document check uses the corrected parser.

固定注册表两次启动子程序。另一组记录显示损坏文档返回后仍能打开有效文件。文档结论采用修正后的解析器。

[Measurements / 实测表](service-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-file-service.md)

## 2026-12-24 · Application launches / 应用启动

Five launches completed in one session. The valid document client ran twice.

同一会话完成五次启动，其中有效文档客户端运行两次。

[Measurements / 实测表](workers-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-independent-workers.md)

## 2026-12-24 · Home and document recovery / 主页与文档恢复

The home view launched the directory viewer, opened a valid, a malformed and a valid document in sequence, then launched the information app.

主页先启动目录查看器，再依次打开有效、损坏、有效文档，最后启动信息应用。

[Measurements / 实测表](directory-2026-12-24.tsv) · [Method / 方法](../../../docs/devlog/2026-12-24-directory-selection.md)

## 2026-12-25 · Document and image navigation / 文档与图片导航

The document viewer opened a two-page file list and returned to the home view. Two separate image tests exercised Back and Exit with a delayed test worker.

文档查看器打开两页文件列表并返回主页。另两次图片测试通过延迟替身分别验证待决期间的返回和退出。

[Measurements / 实测表](sessions-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-document-sessions.md)

## 2026-12-25 · Open a document from the file list / 从文件列表打开文档

The viewer opened the selected name in a separate process. Returning restored the directory, page and highlighted row.

查看器在独立进程打开所选文件。返回时恢复目录、页码与选中行。

[Measurements / 实测表](handoff-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-file-handoff.md)

## 2026-12-25 · Selection after returning from a viewer / 查看器返回后的文件选择

Two names for identical image data remained distinct. A document opened in a separate viewer. The earlier image entry point still worked.

同一图像的两个文件名可分别选中并返回。文档在独立查看器打开，原有图像入口也能使用。

[Measurements / 实测表](restart-2026-12-25.tsv) · [Method / 方法](../../../docs/devlog/2026-12-25-image-handoff-and-restart.md)

## 2026-12-26 · Images and text in one session / 同次启动切换图文

The browser kept the selected name after an image error, a successful decode and a document read in the same boot.

同一次启动中，图像出错、解码成功、读取文档后，浏览器都保留了所选文件名。

[Measurements / 实测表](session-2026-12-26.tsv) · [Method / 方法](../../../docs/devlog/2026-12-26-image-and-document-session.md)

## 2026-12-26 · Document selection / 文档选择

[Read-only measurements / 只读实测](selection-2026-12-26.tsv) · [Method and limits / 方法与边界](../../../docs/devlog/2026-12-26-document-selection.md)
