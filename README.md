<div align="center">
  <img src="assets/branding/project-banner.webp" alt="Symbian Rebuild: from a classic mobile system to modern platforms" width="100%">
  <p><sub>Concept artwork, not a screenshot of a running system.</sub></p>
  <p><strong>Bringing Symbian back to life for modern devices.</strong></p>
  <p><strong>English</strong> · <a href="docs/README.zh-CN.md">简体中文</a></p>
  <p><a href="#project-status">Progress</a> · <a href="results/">Results</a> · <a href="docs/HISTORY.md">Research</a> · <a href="docs/ROADMAP.md">Roadmap</a> · <a href="docs/CHANGELOG.md">Changelog</a> · <a href=".github/CONTRIBUTING.md">Contributing</a></p>
</div>

## Why this project exists

Symbian and Nokia phones left us with unforgettable memories of an era. To pay tribute to the joy Nokia and Symbian once brought us, and to reconnect with who we were back then, I am bringing Symbian out of the archives. My goal is to rebuild it on the foundations of S60v5 so that it can run on modern devices or be emulated on other platforms. I hope fellow Nokia and Symbian enthusiasts can come together to develop and redesign this once-dominant operating system, and breathe new life into it.

Our work combines independent research and upstream open-source development to modernize the general-purpose Symbian core.

## Project status

> **Experimental research project.** Not yet a complete operating system or a downloadable phone firmware.

In QEMU, an ARM64 kernel runs ARM32 E32 applications. In one read-only session the browser recovered from a damaged image, displayed another image and opened a document. Each return restored the selected file. Earlier tests showed a setting surviving normal emulator exit. Clean shutdown, power-loss recovery, a full desktop and modern hardware support remain open.

- [How the reader handles unavailable files](docs/devlog/2026-12-26-document-selection.md) · [Five read-only runs](results/README.md)
- [Images and text in one boot](docs/devlog/2026-12-26-image-and-document-session.md) · [Measurements](results/README.md)
- [Image handoff and settings across boots](docs/devlog/2026-12-25-image-handoff-and-restart.md) · [Measurements](results/README.md)
- [From the file list to the viewer and back](docs/devlog/2026-12-25-file-handoff.md) · [Measurements](results/README.md)
- [File selection and worker sessions](docs/devlog/2026-12-25-document-sessions.md) · [Measurements](results/README.md)
- [Directory selection and service checks](docs/devlog/2026-12-24-directory-selection.md) · [Four measurement tables](results/README.md)
- [Independent workers and input](docs/devlog/2026-12-24-independent-workers.md) · [Four measurement tables](results/README.md)
- [Read-only file round trips, document recovery and image viewing](docs/devlog/2026-12-24-file-service.md) · [Seven guest observations](results/README.md)
- [Character conversion, input, process exits and shared memory](docs/devlog/2026-12-24-integration.md) · [Nine observations](results/README.md)
- [Native app results and six measurement tables](results/README.md) · [Review method](docs/devlog/2026-12-23-native-apps.md)
- [Guest measurements and input hashes](docs/devlog/2026-12-22-guest-results.md)
- [Independent host tool review](docs/devlog/2026-11-11-host-tools.md)

<div align="center">
  <img src="independent/cone-demo/sr046-native-cone.png" alt="Historical native CONE application running in an ARM32 QEMU guest" width="520">
  <p><em>Historical native CONE milestone (2026-10-29). Not a restored S60 desktop.</em></p>
</div>

## Research and results

- [Formal results by module](results/)
- [Development history](docs/HISTORY.md)
- [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md)
- [Independent E32 strict-format validator](independent/e32-tooling/e32strict/)
- [Native CONE milestone](docs/devlog/2026-10-29-SR-046.md)
- [Changelog](docs/CHANGELOG.md)

Historical experiments started on October 20, 2026; NeoSymbian was evaluated as a modernization reference from December 18, 2026. Historical and upstream-based results are identified separately. We make no claim of priority over other projects. The public repository contains curated research and independently verified results rather than a complete system distribution.

## Repository layout

| Directory | Contents |
|---|---|
| [docs/](docs/) | Research, architecture and governance |
| [docs/upstream/](docs/upstream/) | Sources, upstream relationships and pinned revisions |
| [results/](results/) | Reviewed results by module and release status |
| [independent/](independent/) | Independent research and software |
| [LICENSES/](LICENSES/) | License texts and explicit grants |
| [.github/](.github/) | Contribution and security policies |

## Upstream and acknowledgements

- [NeoSymbian/kernel](https://github.com/NeoSymbian/kernel)
- [NeoSymbian/build](https://github.com/NeoSymbian/build)
- [Phorepoc/symbian-2010](https://github.com/Phorepoc/symbian-2010) — upstream of NeoSymbian/build

We acknowledge these projects and their contributors. This repository is independent, not a GitHub fork of those projects, and records the sources, revisions, modifications and licenses of any referenced or derived material.

[Upstream relationships](docs/upstream/UPSTREAM.md) · [Acknowledgements](docs/governance/ACKNOWLEDGEMENTS.md) · [Provenance](docs/governance/PROVENANCE.md)

## Contributing and licensing

Contributions and reproducible technical discussion are welcome.

[Contributing](.github/CONTRIBUTING.md) · [Publication workflow](docs/PUBLICATION.md) · [Security](.github/SECURITY.md) · [Disclaimer](docs/governance/DISCLAIMER.md)

Licensing is determined by origin and explicit grants. Apache-2.0 applies to the specified independent E32 software and four historical source components, and CC BY 4.0 to the listed original text. There is no blanket license. NeoSymbian/build and Phorepoc/symbian-2010 declare EPL-1.0 at repository level; each component's actual terms and notices are preserved. Firmware, SDKs and historic source require separate verification.

[License policy](LICENSE.md) · [License register](LICENSES/LICENSE-GRANTS.md)

For new independent components explicitly designated after rights review, the maintainer has selected [MITNC-1.0 (MIT + No Claude)](LICENSES/MITNC-1.0.txt). Prior grants remain unchanged; this is not an OSI-approved open-source license or a repository-wide restriction.
