# test-materials

OpenPlayX 共享测试素材。

此目录集中大型共享素材及其来源清单、下载和生成脚本。Git 保存脚本、清单和原创小样本；完整素材以分卷附件保存在 GitHub Releases。测试代码和各 Package 的小型测试样本保留在各自仓库。

提交前请先阅读 [AGENTS.md](AGENTS.md)：新增素材目录先补忽略规则，检查单文件大小及素材总量，再检查暂存内容。批量生成或下载的素材应发布到 Release，不能因要求“全部提交”就直接加入 Git。

| 目录 | 内容 | 获取方式 |
| --- | --- | --- |
| `subtitle-sync/` | 字幕同步生成素材、校验清单 | 见 `subtitle-sync/README.md`；从独立 Release 恢复或重新生成 |
| `playback/` | 播放素材、152 项格式清单、来源和校验信息 | 见 `playback/README.md`；运行其中的生成或下载脚本 |
| `fate-suite/` | FFmpeg FATE 原始样本，本地种子库 | 本地已有副本；来源 https://fate-suite.ffmpeg.org/ |
| `matroska-test-files/` | Matroska 上游素材仓库（保留原 `.git`） | https://github.com/ietf-wg-cellar/matroska-test-files |
| `mcp-imdb-testdata/` | IMDb TSV 压缩数据的本地测试副本 | IMDb 数据下载；不是 mcp-imdb 的运行数据目录 |

从 `package-media` 运行播放测试：

```sh
bash tool/test_formats.sh --engine vlc --pack
bash tool/test_public_corpus.sh --engine auto
bash tool/test_advanced.sh
```

以上脚本默认使用同级 `../test-materials/playback`。`OPX_FORMAT_PACK`、`OPX_PUBLIC_CORPUS` 及准备脚本的路径参数可以指定其他素材位置。

素材来源和逐文件许可记录保存在 `playback/manifest.json`、`playback/advanced-manifest.json`、`playback/public/manifest.json` 和各来源的 `SOURCE.json`。本目录不对第三方素材授予额外许可；下载的二进制、上游副本及 IMDb 数据由 `.gitignore` 从 Git 提交排除，并包含在完整素材 Release 中。原创合成样本及其生成脚本保留在播放素材包中。

原始播放运行结果位于 `../package-media/build/formats/`；浏览器验证结果由 `package-media/tool/web_playback_probe.mjs` 写入指定输出路径。原 openplayx-test 本地目录已删除。

## 下载完整素材

字幕同步素材独立发布为 `subtitle-sync-v1`，恢复命令见 [subtitle-sync/README.md](subtitle-sync/README.md)。以下 `materials-v1` 快照保持不变。

[完整素材快照](https://github.com/openplayx/test-materials/releases/tag/materials-v1) 包含 `playback`、FATE、Matroska 和 IMDb 的所有素材文件，排除内部 `.git`、系统缓存和 Python 缓存。每个分卷最多 1 GiB，清单中记录逐文件和逐分卷 SHA-256。

需要 GitHub CLI（`gh`）和 Python 3.12+：

```sh
git clone https://github.com/openplayx/test-materials.git
cd test-materials
python3 tools/restore_release.py
# 也可以只恢复一类素材
python3 tools/restore_release.py --group playback
```

恢复脚本下载 Release 分卷，先验证分卷，再流式解包并核对每个文件；已下载且校验通过的分卷会复用。无需将分卷合并成额外的大文件。请为下载缓存和恢复后的素材各预留约 24 GB 空间，恢复后可删除 `.release-cache/`。

`release-manifest.json` 固定本次快照的文件、大小与哈希。可用以下命令生成新快照，输出必须位于本仓库之外：

```sh
python3 tools/pack_release.py --out /tmp/openplayx-materials-release
```

`SHA256SUMS` 随 Release 提供；第三方素材的来源和许可记录继续由原始清单及随包文档保留，不统一套用代码许可证。
