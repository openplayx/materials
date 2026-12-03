# OpenPlayX 格式兼容性测试包（ALL-209）

## 稀有音频补充（2026-12-03）

`build_rare_audio.py` 生成原创 SID、DSIK DSM、UNIMod、CRI AAX、未加密 AAX 品牌 AAC、NICE NMF、Kodi XSP 和 CDA 描述文件。
传入 `--vgaudio-source /path/to/VGAudio` 可使用当前 .NET SDK 编译固定上游源码，补建 DSP/HPS/YMF；
也可传 `--vgaudio-cli /path/to/VGAudioCli.dll --vgaudio-revision <commit>` 指定已编译工具。
所有音频均为原创合成内容，按 CC0-1.0 提供。哈希、工具版本及格式结构说明在 `rare-audio-manifest.json`；
主清单和索引由生成器同步。`probe_method` 明确区分 ffprobe 与生成器结构检查。
XSP/CDA 为引用场景，不当作普通音频文件；ADPLUG 经用户确认按不适用关闭。

macOS 与 iOS 26.5 模拟器均已通过九个音频文件及 XSP 查询结果的实际播放。完整平台结果、Seek、边界及复现见
`../../package-media/formats/RARE_AUDIO.md`。clear AAX 为原创未加密容器，非 Audible 服务下载；
不实现 DRM 绕过。CDA 软件已完成，用户确认保留真实光驱/音频 CD 设备验收。
生成样本和局部实测不等于所有平台/变体兼容。

本包将父任务的 152 条子任务与测试素材/外部来源/缺失状态一一对应。请先阅读 INDEX.md，自动化流程使用 manifest.json。所有 `fixtures/` 下的文件为本地原创合成内容；常规媒体经 ffprobe 读取，稀有格式的结构检查方式见逐项 `probe_method`，引用格式为自建合法引用。素材状态不代表播放验收，新增稀有音频的 App 实测见上节；尚无本轮真机播放验收。部分样本只覆盖基础变体，不能证明 HDR 真机输出、无损直通或完整光盘支持。

- `fixtures/`：实际生成的小型媒体和字幕文件，按类别存放。大部分 3 秒；DV、4K 等体积较大。部分视频没有音轨，用于单编码验证；需要 A/V 同步时另加音轨。字幕可与 `fixtures/common/baseline.mp4` 配对。合成内容可用于项目回归测试。
- `manifest.json`：任务 ID、素材路径、SHA-256、文件大小、ffprobe 结果、外部来源及状态。
- `INDEX.md`：人类可读的 152 条索引。
- `build_fixtures.py`：复现合成素材的脚本（Python 3、FFmpeg/ffprobe 7+，需相应编解码器）；`make_manifest.py`：刷新素材索引。
- `fetch_samples.py`：明确指定任务、确认许可后下载外部具名文件候选，生成外部哈希和探测结果，不自动下载任何内容。

## 使用

```bash
# 在解压目录启动 HTTP 服务，测试 ASX、STRM 和 PLS（本机使用）
python3 -m http.server 8765 --bind 127.0.0.1

# 查看某个素材的真实编码和封装
ffprobe -v error -show_format -show_streams -of json fixtures/video/hevc-10.mp4

# 审核对应素材许可后，下载 VC-1 回归文件（需要联网）
python3 fetch_samples.py --issue ALL-296 --rights-reviewed
```

外部来源是公开测试库或其源码中引用的文件，不代表单文件许可已核实。本环境无法下载这些外部二进制；请在本地先确认许可、下载成功、SHA-256、媒体结构、实际编解码及是否完整，再纳入 CI。外部文件候选可能是截断或回归边界素材；部分使用编码对应的实际容器，而非所列后缀，不应宣称后缀验证通过。不要将商业电影片段或未核实版权的测试文件直接提交公共 GitHub 仓库。需要特殊设备、完整目录或播放会话的任务，仍需对应场景验收。`needs_sample` 为真实缺口，不能用假文件替代。

状态：`local_media`（本地媒体/字幕，经 ffprobe）、`local_reference`（本地引用文件，需配套素材）、`external_file`（外部明确文件候选）、`external_listed_sample`（公开页面具名样本，手工下载）、`needs_sample`（未锁定具体素材）、`scenario`（需服务/测试框架）。

## 高级播放补充素材（2026-11-26）

`build_advanced.py --tsmuxer /path/to/tsMuxeR --download-dv` 可重建原创 HDR10+、未加密 BDMV、PAL DVD VIDEO_TS，以及浏览器 fMP4/HLS 素材；需要 FFmpeg（x264/x265）、ffprobe、dvdauthor 和 tsMuxer 2.7+。生成器检查 HDR10+ 全部帧的动态元数据确实在 400/1000 nit 两组值间变化，并登记目录内所有文件的 SHA-256。

`--download-dv` 显式下载 Jellyfin Test Videos 的 P5/P8.1/P8.4 1080p 素材（Gnattu，CC BY-SA 4.0），按固定官方 SHA-256 校验。外部二进制和生成的较大光盘目录不提交 Git；来源、许可、哈希及探测结果记录在 `advanced-manifest.json`，主 manifest 同步对应任务。新增状态 `local_disc` 表示完整本地目录，`external_downloaded` 表示已下载校验的外部媒体；都不表示实际 HDR 显示模式验收通过。

package-media 使用 `tool/test_advanced.sh` 执行对应原生播放回归。Web 最小验证见 `../../package-media/tool/web_playback_probe.mjs`，运行方式见 package-media 的 README。
