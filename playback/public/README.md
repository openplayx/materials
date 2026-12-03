# OpenPlayX 公开媒体测试素材库（ALL-370）

- 更新时间：`2026-11-26T12:59:18+11:00`
- 下载/校验脚本：`python3 test-materials/playback/fetch_public_corpus.py`（支持重试、限大小、SHA-256 去重与离线复用）
- 说明：各来源独立存放在子目录中，并附带 `SOURCE.json` 记录来源 URL、commit hash（Git 仓库）或 HTTP 元数据、下载时间、许可证和 `ffprobe` 校验结果。下载的二进制素材不提交 Git。

## 来源总览

| 来源目录 | 来源名称 | Commit / 版本 | 许可证 | 样本数 | 状态 |
|---|---|---|---|---|---|
| `jellyfin-test-videos/` | [Jellyfin Test Videos](https://tor1.mirror.jellyfin.org/test-videos/) | HTTP mirror | CC-BY-SA-4.0 (Gnattu / Jellyfin) | 100 | 100/100 ready |
| `matroska-test-files/` | [Matroska Test Files (IETF CELLAR)](https://github.com/ietf-wg-cellar/matroska-test-files) | `e6965e5ca666` | CC-BY-3.0 (Big Buck Bunny / Matroska conformance test suite) | 8 | 8/8 ready |
| `ffmpeg-fate/` | [FFmpeg FATE Suite](https://fate-suite.ffmpeg.org/) | HTTP mirror | Mixed upstream test vectors (download on demand; do not commit binaries) | 72 | 72/72 ready |
| `ffmpeg-samples/` | [FFmpeg Samples Archive](https://samples.ffmpeg.org/) | HTTP mirror | Mixed archival test samples (download on demand; do not commit binaries) | 6 | 6/6 ready |
| `libxmp/` | [libxmp Test Data](https://github.com/libxmp/libxmp/tree/master/test-dev/data) | `5c63c2f7809d` | MIT / Public domain test modules (see libxmp repository) | 20 | 20/20 ready |
| `kodi-samples/` | [Kodi Test Samples](https://kodi.wiki/view/Samples) | HTTP mirror | Third-party public test clips linked from Kodi Wiki (download on demand; do not commit binaries) | 3 | 3/3 ready |
| `pixeltools/` | [PixelTools Closed Caption Samples](https://embeddedmpeg.pixeltools.com/tech_tip_closed_captioning_formats.html) | HTTP mirror | Public technical demonstration sample (download on demand; do not commit binaries) | 1 | 1/1 ready |
| `vgaudio/` | [VGAudio](https://github.com/Thealexbarney/VGAudio) | `9d8f6ea04c83` | MIT | 0 | reference_tool_only |
| `vgmstream/` | [vgmstream](https://github.com/vgmstream/vgmstream) | `025860b137a3` | ISC / Custom | 0 | reference_tool_only |
| `modland/` | [Modland Module Archive](https://modland.com/pub/modules/) | HTTP mirror | Individual tracker artists (per-file license unverified) | 0 | manual_reference_only |

## 样本明细

| 来源 | 文件 | Linear | 大小 (KB) | 格式 / 编码 | 时长 (ms) | SHA-256 (前 12 位) | 下载时间 |
|---|---|---|---|---|---|---|---|
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AVC_10M.mp4` | ALL-370, ALL-286 | 36698.1 | h264 | 29950 | `8046bfa719f1` | `2026-11-26T10:10:39+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AVC_15M.mp4` | ALL-370, ALL-286 | 54872.8 | h264 | 29950 | `14783b686c83` | `2026-11-26T10:10:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AVC_20M.mp4` | ALL-370, ALL-286 | 72685.0 | h264 | 29950 | `e819c38aa63b` | `2026-11-26T10:10:48+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AVC_30M.mp4` | ALL-370, ALL-286 | 107978.1 | h264 | 29950 | `9851037c599b` | `2026-11-26T10:11:25+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AVC_3M.mp4` | ALL-370, ALL-286 | 11037.3 | h264 | 29950 | `30f19d65b19f` | `2026-11-26T09:03:01+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AVC_5M.mp4` | ALL-370, ALL-286 | 18383.2 | h264 | 29950 | `490bfe6f2d3b` | `2026-11-26T10:10:20+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_100M.mp4` | ALL-370, ALL-286 | 359911.3 | h264 | 29950 | `916241477ffe` | `2026-11-26T10:14:13+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_150M.mp4` | ALL-370, ALL-286 | 539875.4 | h264 | 29950 | `71b6633c593a` | `2026-11-26T10:15:31+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_40M.mp4` | ALL-370, ALL-286 | 143972.0 | h264 | 29950 | `247511299989` | `2026-11-26T10:12:01+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_50M.mp4` | ALL-370, ALL-286 | 179960.1 | h264 | 29950 | `a2c87a91bce4` | `2026-11-26T10:12:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_60M.mp4` | ALL-370, ALL-286 | 215946.5 | h264 | 29950 | `8e7fe5d2f4ff` | `2026-11-26T10:13:18+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_70M.mp4` | ALL-370, ALL-286 | 251948.4 | h264 | 29950 | `69ddf393933a` | `2026-11-26T10:14:38+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_80M.mp4` | ALL-370, ALL-286 | 287934.6 | h264 | 29950 | `967118067e46` | `2026-11-26T10:14:19+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AVC_90M.mp4` | ALL-370, ALL-286 | 323924.4 | h264 | 29950 | `508f4ae2efb7` | `2026-11-26T10:15:52+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_AVC_150M.mp4` | ALL-370, ALL-286 | 555101.4 | h264 | 29950 | `fb71c631eea4` | `2026-11-26T10:20:26+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_10M.mp4` | ALL-370, ALL-290 | 36532.6 | av1 | 29950 | `f4acf3bea9ca` | `2026-11-26T10:14:23+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_15M.mp4` | ALL-370, ALL-290 | 54766.7 | av1 | 29950 | `8f4e7f52a810` | `2026-11-26T10:14:56+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_20M.mp4` | ALL-370, ALL-290 | 73002.4 | av1 | 29950 | `24acc3a7fcb5` | `2026-11-26T10:15:28+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_25M.mp4` | ALL-370, ALL-290 | 91267.4 | av1 | 29950 | `c8b5d9c97eec` | `2026-11-26T10:15:28+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_30M.mp4` | ALL-370, ALL-290 | 109601.4 | av1 | 29950 | `fe29595a2e60` | `2026-11-26T10:15:31+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_3M.mp4` | ALL-370, ALL-290 | 10953.0 | av1 | 29950 | `a11793902fdc` | `2026-11-26T09:03:06+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_10bit_5M.mp4` | ALL-370, ALL-290 | 18236.6 | av1 | 29950 | `f4b3866f43b4` | `2026-11-26T10:15:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_100M.mp4` | ALL-370, ALL-290 | 362911.3 | av1 | 29950 | `2ff179d4e875` | `2026-11-26T10:19:09+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_40M.mp4` | ALL-370, ALL-290 | 146023.8 | av1 | 29950 | `fb983a54771f` | `2026-11-26T10:16:56+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_50M.mp4` | ALL-370, ALL-290 | 182845.4 | av1 | 29950 | `85727413e0f4` | `2026-11-26T10:17:26+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_60M.mp4` | ALL-370, ALL-290 | 219270.5 | av1 | 29950 | `94b4288a88f6` | `2026-11-26T10:17:43+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_70M.mp4` | ALL-370, ALL-290 | 255786.8 | av1 | 29950 | `684ad4c2e98e` | `2026-11-26T10:19:36+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_80M.mp4` | ALL-370, ALL-290 | 291951.5 | av1 | 29950 | `35859d1b9640` | `2026-11-26T10:20:18+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_10bit_90M.mp4` | ALL-370, ALL-290 | 328378.9 | av1 | 29950 | `a3e4d802a12b` | `2026-11-26T10:20:50+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_AV1_10bit_100M.mp4` | ALL-370, ALL-290 | 365439.5 | av1 | 29950 | `1b0035f24b3c` | `2026-11-26T10:22:26+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_10M.mp4` | ALL-370, ALL-287 | 36332.2 | hevc | 29950 | `a75296d37987` | `2026-11-26T10:19:34+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_15M.mp4` | ALL-370, ALL-287 | 54005.7 | hevc | 29950 | `f04c428bee9a` | `2026-11-26T10:19:54+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_20M.mp4` | ALL-370, ALL-287 | 72445.2 | hevc | 29950 | `70bcb52924f3` | `2026-11-26T10:20:17+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_25M.mp4` | ALL-370, ALL-287 | 91326.1 | hevc | 29950 | `47d3491ded59` | `2026-11-26T10:20:32+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_30M.mp4` | ALL-370, ALL-287 | 109849.6 | hevc | 29950 | `8bb1097e0c89` | `2026-11-26T10:21:32+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_3M.mp4` | ALL-370, ALL-287 | 11047.2 | hevc | 29950 | `92f37ccb4b4f` | `2026-11-26T09:24:26+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_8bit_5M.mp4` | ALL-370, ALL-287 | 18374.1 | hevc | 29950 | `937d926ba264` | `2026-11-26T10:20:53+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_100M.mp4` | ALL-370, ALL-287 | 359899.0 | hevc | 29950 | `796393f18e70` | `2026-11-26T10:23:13+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_150M.mp4` | ALL-370, ALL-287 | 527161.3 | hevc | 29950 | `fb9decc88eca` | `2026-11-26T10:26:47+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_40M.mp4` | ALL-370, ALL-287 | 143959.4 | hevc | 29950 | `9156b1936fef` | `2026-11-26T10:21:58+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_50M.mp4` | ALL-370, ALL-287 | 179947.3 | hevc | 29950 | `7078aba598ab` | `2026-11-26T10:22:52+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_60M.mp4` | ALL-370, ALL-287 | 215934.3 | hevc | 29950 | `76845b36fd06` | `2026-11-26T10:23:34+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_70M.mp4` | ALL-370, ALL-287 | 251935.8 | hevc | 29950 | `e347b957d568` | `2026-11-26T10:23:42+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_80M.mp4` | ALL-370, ALL-287 | 287922.6 | hevc | 29950 | `e9f2d7d4e50e` | `2026-11-26T10:25:36+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_8bit_90M.mp4` | ALL-370, ALL-287 | 323911.7 | hevc | 29950 | `d9340d7035f9` | `2026-11-26T10:26:51+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_HEVC_8bit_150M.mp4` | ALL-370, ALL-287 | 539863.1 | hevc | 29950 | `48997afd8f09` | `2026-11-26T10:28:53+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_10bit_10M.mp4` | ALL-370, ALL-287 | 36339.5 | hevc | 29950 | `54a3dabca1cf` | `2026-11-26T10:24:12+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_10bit_15M.mp4` | ALL-370, ALL-287 | 53980.8 | hevc | 29950 | `78f12cd6627a` | `2026-11-26T10:23:54+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_10bit_20M.mp4` | ALL-370, ALL-287 | 71977.9 | hevc | 29950 | `ca418f0fe983` | `2026-11-26T10:24:39+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_10bit_30M.mp4` | ALL-370, ALL-287 | 109118.7 | hevc | 29950 | `2e80a75b6c96` | `2026-11-26T10:25:21+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_10bit_3M.mp4` | ALL-370, ALL-287 | 11043.9 | hevc | 29950 | `b4dc866907df` | `2026-11-26T09:24:31+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_10bit_5M.mp4` | ALL-370, ALL-287 | 18377.3 | hevc | 29950 | `d86924378010` | `2026-11-26T10:25:01+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_100M.mp4` | ALL-370, ALL-287 | 359897.7 | hevc | 29950 | `b0ecff5b327b` | `2026-11-26T10:28:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_150M.mp4` | ALL-370, ALL-287 | 539863.1 | hevc | 29950 | `08bec9446750` | `2026-11-26T10:31:53+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_40M.mp4` | ALL-370, ALL-287 | 143959.1 | hevc | 29950 | `738a7fb8fd95` | `2026-11-26T09:25:05+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_50M.mp4` | ALL-370, ALL-287 | 179946.8 | hevc | 29950 | `d6b58215a562` | `2026-11-26T10:26:55+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_60M.mp4` | ALL-370, ALL-287 | 215933.8 | hevc | 29950 | `29464b4ccea8` | `2026-11-26T10:29:31+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_70M.mp4` | ALL-370, ALL-287 | 251934.9 | hevc | 29950 | `2a9e857b00d5` | `2026-11-26T10:28:54+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_80M.mp4` | ALL-370, ALL-287 | 287922.0 | hevc | 29950 | `7c2da0f3d2bb` | `2026-11-26T10:30:13+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_10bit_90M.mp4` | ALL-370, ALL-287 | 323911.1 | hevc | 29950 | `cd107cda4212` | `2026-11-26T10:32:32+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_HEVC_10bit_150M.mp4` | ALL-370, ALL-287 | 539862.7 | hevc | 29950 | `5f7b6124b398` | `2026-11-26T10:33:50+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_HDR10_10M.mp4` | ALL-370, ALL-287, ALL-323 | 35986.7 | hevc | 29950 | `ab2e96af8fef` | `2026-11-26T09:03:23+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_HDR10_15M.mp4` | ALL-370, ALL-287, ALL-323 | 53980.3 | hevc | 29950 | `9d26f85851df` | `2026-11-26T10:29:06+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_HDR10_20M.mp4` | ALL-370, ALL-287, ALL-323 | 71977.3 | hevc | 29950 | `d3c320b1410c` | `2026-11-26T10:29:50+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_HDR10_30M.mp4` | ALL-370, ALL-287, ALL-323 | 107965.1 | hevc | 29950 | `0a841a0a9278` | `2026-11-26T10:30:16+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_HDR10_3M.mp4` | ALL-370, ALL-287, ALL-323 | 11033.9 | hevc | 29950 | `d43f63928630` | `2026-11-26T10:30:07+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_HEVC_HDR10_5M.mp4` | ALL-370, ALL-287, ALL-323 | 17991.4 | hevc | 29950 | `f3237c0436c3` | `2026-11-26T10:30:24+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_100M.mp4` | ALL-370, ALL-287, ALL-323 | 359897.0 | hevc | 29950 | `0a010dc70d9a` | `2026-11-26T10:34:11+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_150M.mp4` | ALL-370, ALL-287, ALL-323 | 539862.7 | hevc | 29950 | `f1d2b5cb1155` | `2026-11-26T10:35:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_40M.mp4` | ALL-370, ALL-287, ALL-323 | 143958.9 | hevc | 29950 | `da108da49915` | `2026-11-26T10:31:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_50M.mp4` | ALL-370, ALL-287, ALL-323 | 179946.5 | hevc | 29950 | `fef5c96cdf5d` | `2026-11-26T10:33:25+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_60M.mp4` | ALL-370, ALL-287, ALL-323 | 215933.6 | hevc | 29950 | `28e48d84f49b` | `2026-11-26T10:34:33+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_70M.mp4` | ALL-370, ALL-287, ALL-323 | 251934.7 | hevc | 29950 | `0d125707dd81` | `2026-11-26T10:34:51+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_80M.mp4` | ALL-370, ALL-287, ALL-323 | 287921.7 | hevc | 29950 | `9c9b400c7341` | `2026-11-26T10:36:00+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_HEVC_HDR10_90M.mp4` | ALL-370, ALL-287, ALL-323 | 323910.8 | hevc | 29950 | `9ea82720a51d` | `2026-11-26T10:36:43+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_HEVC_HDR10_150M.mp4` | ALL-370, ALL-287, ALL-323 | 539862.5 | hevc | 29950 | `b2c33a727f73` | `2026-11-26T10:39:35+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_10M.mp4` | ALL-370, ALL-290, ALL-323 | 36531.0 | av1 | 29950 | `0d61ab8b4de1` | `2026-11-26T09:03:37+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_15M.mp4` | ALL-370, ALL-290, ALL-323 | 54852.0 | av1 | 29950 | `675817af2f59` | `2026-11-26T10:34:56+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_20M.mp4` | ALL-370, ALL-290, ALL-323 | 73046.8 | av1 | 29950 | `b64fb5a2a563` | `2026-11-26T10:35:35+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_25M.mp4` | ALL-370, ALL-290, ALL-323 | 91025.6 | av1 | 29950 | `50d2b888f5f8` | `2026-11-26T10:35:39+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_30M.mp4` | ALL-370, ALL-290, ALL-323 | 108693.4 | av1 | 29950 | `e9eb0738ec56` | `2026-11-26T10:36:24+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_3M.mp4` | ALL-370, ALL-290, ALL-323 | 10948.4 | av1 | 29950 | `468c03a1121d` | `2026-11-26T10:35:57+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_AV1_HDR10_5M.mp4` | ALL-370, ALL-290, ALL-323 | 18249.7 | av1 | 29950 | `e40d52e6ac65` | `2026-11-26T10:35:58+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_100M.mp4` | ALL-370, ALL-290, ALL-323 | 332351.0 | av1 | 29950 | `5061ad3b30ad` | `2026-11-26T10:40:02+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_40M.mp4` | ALL-370, ALL-290, ALL-323 | 146073.7 | av1 | 29950 | `b103cb6d6bd8` | `2026-11-26T10:37:28+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_50M.mp4` | ALL-370, ALL-290, ALL-323 | 182382.5 | av1 | 29950 | `e2bb6bb295e3` | `2026-11-26T10:37:47+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_60M.mp4` | ALL-370, ALL-290, ALL-323 | 218892.3 | av1 | 29950 | `e2fc397ffae5` | `2026-11-26T10:38:56+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_70M.mp4` | ALL-370, ALL-290, ALL-323 | 255409.8 | av1 | 29950 | `6b07e3251247` | `2026-11-26T10:39:18+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_80M.mp4` | ALL-370, ALL-290, ALL-323 | 289120.0 | av1 | 29950 | `85cea9d83c8d` | `2026-11-26T10:40:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_AV1_HDR10_90M.mp4` | ALL-370, ALL-290, ALL-323 | 314375.3 | av1 | 29950 | `8570045730d3` | `2026-11-26T10:40:42+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_AV1_HDR10_100M.mp4` | ALL-370, ALL-290, ALL-323 | 365299.5 | av1 | 29950 | `ae3cc22fc0e4` | `2026-11-26T10:42:44+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_DV_P5.mp4` | ALL-370, ALL-287, ALL-325 | 48866.4 | hevc | 29950 | `c0dedeeef7d1` | `2026-11-26T07:15:34+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_DV_P8.1.mp4` | ALL-370, ALL-287, ALL-325 | 47069.3 | hevc | 29950 | `266cda3ffbf4` | `2026-11-26T07:15:31+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_1080p_DV_P8.4.mp4` | ALL-370, ALL-287, ALL-325 | 51507.5 | hevc | 29950 | `eaf21cc55e31` | `2026-11-26T07:15:40+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_DV_P5.mp4` | ALL-370, ALL-287, ALL-325 | 161150.5 | hevc | 29950 | `ce1a018a7041` | `2026-11-26T10:40:41+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_DV_P8.1.mp4` | ALL-370, ALL-287, ALL-325 | 122212.0 | hevc | 29950 | `91e20e16b138` | `2026-11-26T10:40:49+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_4K_DV_P8.4.mp4` | ALL-370, ALL-287, ALL-325 | 187467.5 | hevc | 29950 | `d557660d593a` | `2026-11-26T10:42:13+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_DV_P5.mp4` | ALL-370, ALL-287, ALL-325 | 247619.3 | hevc | 29950 | `006932a99001` | `2026-11-26T10:43:07+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_DV_P8.1.mp4` | ALL-370, ALL-287, ALL-325 | 193611.8 | hevc | 29950 | `9d6893b4e94e` | `2026-11-26T10:42:36+11:00` |
| `jellyfin-test-videos` | `Test_Jellyfin_8K_DV_P8.4.mp4` | ALL-370, ALL-287, ALL-325 | 283581.6 | hevc | 29950 | `a538b6622c08` | `2026-11-26T10:43:21+11:00` |
| `matroska-test-files` | `test1.mkv` | ALL-370 | 22792.3 | msmpeg4v2 + mp3 | 87336 | `0996a309ff20` | `2026-11-26T09:03:44+11:00` |
| `matroska-test-files` | `test2.mkv` | ALL-370 | 20647.2 | h264 + aac | 47509 | `5b53d306e56f` | `2026-11-26T09:25:12+11:00` |
| `matroska-test-files` | `test3.mkv` | ALL-370 | 20567.8 | h264 + mp3 | 49064 | `1722b0d93a6e` | `2026-11-26T09:25:14+11:00` |
| `matroska-test-files` | `test4.mkv` | ALL-370 | 20814.4 | theora + vorbis | - | `43df750a2a01` | `2026-11-26T09:25:16+11:00` |
| `matroska-test-files` | `test5.mkv` | ALL-370 | 31018.3 | h264 + aac + sub(subrip) | 46665 | `92acdc33bb0b` | `2026-11-26T09:03:48+11:00` |
| `matroska-test-files` | `test6.mkv` | ALL-370 | 22796.8 | msmpeg4v2 + mp3 | 87336 | `7cad84b43411` | `2026-11-26T09:25:21+11:00` |
| `matroska-test-files` | `test7.mkv` | ALL-370 | 21336.4 | h264 + aac | 37043 | `95b21c92ad5a` | `2026-11-26T09:25:26+11:00` |
| `matroska-test-files` | `test8.mkv` | ALL-370 | 20727.3 | h264 + aac | 47341 | `9dddcd1550b8` | `2026-11-26T09:25:30+11:00` |
| `ffmpeg-fate` | `SA00040.vc1` | ALL-370, ALL-296 | 23.5 | vc1 | - | `898035e63cfe` | `2026-11-26T09:03:49+11:00` |
| `ffmpeg-fate` | `master_audio_7.1_24bit.dts` | ALL-370, ALL-308 | 6443.5 | dts | - | `227f1008f952` | `2026-11-26T09:04:01+11:00` |
| `ffmpeg-fate` | `atmos.thd` | ALL-370, ALL-309 | 57.4 | truehd | - | `020c9b9e67f8` | `2026-11-26T09:04:03+11:00` |
| `ffmpeg-fate` | `PVA_test-partial.pva` | ALL-370, ALL-225 | 1024.0 | mpeg2video + mp2 | 2450 | `2cf38eeb0631` | `2026-11-26T06:37:01+11:00` |
| `ffmpeg-fate` | `fli-engines.fli` | ALL-370, ALL-236 | 1552.5 | flic | - | `d0c536ad4481` | `2026-11-26T06:37:10+11:00` |
| `ffmpeg-fate` | `witchblade-51kbps.nsv` | ALL-370, ALL-239 | 377.1 | vp3 + mp3 | 60460 | `5df6d30af1eb` | `2026-11-26T06:37:12+11:00` |
| `ffmpeg-fate` | `Today.nuv` | ALL-370, ALL-240 | 346.8 | nuv + pcm_s16le | 2128 | `1821db180d44` | `2026-11-26T06:37:14+11:00` |
| `ffmpeg-fate` | `Vertical400kbit.sorenson3.mov` | ALL-370, ALL-243 | 3087.9 | svq3 + adpcm_ima_qt | 43577 | `2231f6e48999` | `2026-11-26T06:37:21+11:00` |
| `ffmpeg-fate` | `vp31.avi` | ALL-370, ALL-245 | 620.0 | vp3 | 4560 | `457f17e9ebe4` | `2026-11-26T06:37:27+11:00` |
| `ffmpeg-fate` | `luckynight-partial.shn` | ALL-370, ALL-251 | 1024.0 | shorten | - | `84e58dfb03c6` | `2026-11-26T06:37:32+11:00` |
| `ffmpeg-fate` | `luckynight-mac394b1-c2000.ape` | ALL-370, ALL-252 | 320.3 | ape | 60480 | `c17918e48df2` | `2026-11-26T06:50:37+11:00` |
| `ffmpeg-fate` | `4.75k.amr` | ALL-370, ALL-264 | 3.6 | amr_nb | 5680 | `02f83e3d2cf7` | `2026-11-26T06:37:35+11:00` |
| `ffmpeg-fate` | `seed-6k60.awb` | ALL-370, ALL-265 | 11.5 | amr_wb | 10240 | `5cd9696ce3b0` | `2026-11-26T06:37:37+11:00` |
| `ffmpeg-fate` | `inside-mp7.mpc` | ALL-370, ALL-267, ALL-268, ALL-269 | 243.8 | musepack7 | 11912 | `0e23d692f39d` | `2026-11-26T06:37:39+11:00` |
| `ffmpeg-fate` | `MovText_capability_tester.mp4` | ALL-370 | 0.8 | mov,mp4,m4a,3gp,3g2,mj2 + sub(mov_text) | 8140 | `636ba1bdf1ab` | `2026-11-26T09:04:04+11:00` |
| `ffmpeg-fate` | `dtsx_7.1.4_24bit.dts` | ALL-370, ALL-310 | 17.1 | dts | - | `f3b5ac8a758f` | `2026-11-26T09:25:32+11:00` |
| `ffmpeg-fate` | `bush.aa` | ALL-370, ALL-273 | 55.0 | sipr | 5369163 | `d6843dad546b` | `2026-11-26T06:37:46+11:00` |
| `ffmpeg-fate` | `Closedcaption_rollup.m2v` | ALL-370, ALL-320 | 1543.0 | mpeg2video | - | `d03cfbc04957` | `2026-11-26T09:25:35+11:00` |
| `ffmpeg-fate` | `shakespr_partial.adp` | ALL-370, ALL-358 | 32.0 | adpcm_dtk | 597 | `d80cbb67c05a` | `2026-11-26T06:38:05+11:00` |
| `ffmpeg-fate` | `vobsub.idx` | ALL-370, ALL-315 | 2.5 | vobsub + sub(dvd_subtitle) | - | `c4d073e2bbf5` | `2026-11-26T09:25:36+11:00` |
| `ffmpeg-fate` | `vobsub.sub` | ALL-370, ALL-315 | 174.0 | mpeg + sub(dvd_subtitle) | 227335 | `5f6ac43324e5` | `2026-11-26T09:25:38+11:00` |
| `ffmpeg-fate` | `pgs_sub.sup` | ALL-370, ALL-316 | 48.2 | sup + sub(hdmv_pgs_subtitle) | - | `ce6d8ed89cf5` | `2026-11-26T09:25:40+11:00` |
| `ffmpeg-fate` | `frames_refs_short_signaling.ivf` | ALL-370, ALL-290 | 69.9 | av1 | 1667 | `d9136e7e427a` | `2019-01-31T08:09:26+11:00` |
| `ffmpeg-fate` | `RRSF49-short.webm` | ALL-370, ALL-288 | 100.0 | vp8 + vorbis | 31791 | `c65ae09e0a86` | `2016-02-29T12:11:44+11:00` |
| `ffmpeg-fate` | `mpeg2_field_encoding.ts` | ALL-370, ALL-291 | 781.2 | mpeg2video | 1620 | `9688333a145b` | `2010-07-11T08:56:30+10:00` |
| `ffmpeg-fate` | `fragmented.mp4` | ALL-370, ALL-286 | 298.1 | h264 + aac | 3008 | `e8e916c5c9e1` | `2026-03-09T00:30:22+11:00` |
| `ffmpeg-fate` | `wmv_drm.wmv` | ALL-370, ALL-295 | 195.3 | wmv3 + wmavoice | 5804 | `a2eaeef08e74` | `2010-08-23T01:49:23+10:00` |
| `ffmpeg-fate` | `ra_cook.rm` | ALL-370, ALL-242 | 48.8 | cook | 16716 | `5c7a13412f8c` | `2010-07-11T04:45:05+10:00` |
| `ffmpeg-fate` | `test72x72.rmhd` | ALL-370 | 32.0 | rv60 | 39962 | `61c04ddcc033` | `2024-10-30T23:38:10+11:00` |
| `ffmpeg-fate` | `Enigma_Principles_of_Lust-part.flv` | ALL-370 | 500.0 | h264 + aac | 210210 | `a0b6d22bd690` | `2016-04-03T05:38:53+10:00` |
| `ffmpeg-fate` | `C0023S01.mxf` | ALL-370 | 1152.0 | mpeg4 + pcm_alaw | 3800 | `1640597fafca` | `2006-08-02T03:05:46+10:00` |
| `ffmpeg-fate` | `law-and-order-partial.wtv` | ALL-370, ALL-228 | 1024.0 | mpeg2video + mp2 + sub(dvb_subtitle) | 155461 | `1eb14237d0ed` | `2012-01-07T17:46:34+11:00` |
| `ffmpeg-fate` | `bug821-2.asf` | ALL-370 | 113.2 | msmpeg4v3 | 1714 | `3bf1768d1a2b` | `2015-08-18T20:44:27+10:00` |
| `ffmpeg-fate` | `h264small.ts` | ALL-370 | 16.2 | h264 | 4933 | `5e999d972e3d` | `2018-06-27T04:29:10+10:00` |
| `ffmpeg-fate` | `ilbc-lost.mov` | ALL-370 | 10.0 | ilbc | 5000 | `969146afc235` | `2026-11-22T06:11:50+11:00` |
| `ffmpeg-fate` | `spherical.mkv` | ALL-370 | 79.1 | h264 | 4800 | `91d0895da47b` | `2016-12-07T04:53:11+11:00` |
| `ffmpeg-fate` | `empty_theora_packets.ogv` | ALL-370, ALL-294 | 4.9 | theora | 6280 | `de42934c0ad6` | `2025-02-21T00:31:40+11:00` |
| `ffmpeg-fate` | `binkaudio_rdft.bik` | ALL-370 | 195.3 | binkvideo + binkaudio_rdft | 11200 | `c3837a443cd5` | `2010-08-23T08:41:15+10:00` |
| `ffmpeg-fate` | `wetlogo.smk` | ALL-370 | 707.1 | smackvideo + smackaudio | 7100 | `dfba9d646f08` | `2003-01-31T10:00:00+11:00` |
| `ffmpeg-fate` | `potter512-400-partial.avi` | ALL-370 | 400.0 | vp5 + speex | 8050 | `9be2d439ea5c` | `2009-09-27T05:02:58+10:00` |
| `ffmpeg-fate` | `interlaced32x32.avi` | ALL-370 | 64.7 | vp6 | 6565 | `a5850478c339` | `2024-10-30T23:38:34+11:00` |
| `ffmpeg-fate` | `ct_ending_cut.mov` | ALL-370 | 14.1 | svq1 | 2000 | `b1d1b46b0f95` | `2015-02-16T06:16:41+11:00` |
| `ffmpeg-fate` | `cavs.mpg` | ALL-370 | 2000.0 | cavs + mp2 | 6288 | `e87983a123d6` | `2012-12-31T23:49:10+11:00` |
| `ffmpeg-fate` | `al_sbr_ps_04_new.mp4` | ALL-370, ALL-299 | 27.9 | aac | 6784 | `f5b3271f3401` | `2017-05-24T09:33:15+10:00` |
| `ffmpeg-fate` | `millers_crossing_4.0.ac3` | ALL-370, ALL-304 | 93.0 | ac3 | 1984 | `faa06c7b1ccb` | `2012-09-13T07:33:15+10:00` |
| `ffmpeg-fate` | `audio_id_ims_25fps.ts` | ALL-370 | 70.3 | ac4 | 3960 | `72d268dc5457` | `2026-10-07T22:49:55+11:00` |
| `ffmpeg-fate` | `csi_miami_5.1_256_spx_small.eac3` | ALL-370, ALL-305 | 47.0 | eac3 | 1504 | `84f50317a49a` | `2011-06-10T02:56:48+10:00` |
| `ffmpeg-fate` | `tos.ogg` | ALL-370, ALL-302 | 39.4 | vorbis | 3033 | `2e9e3aa9b721` | `2026-07-03T22:58:46+10:00` |
| `ffmpeg-fate` | `packed_maindata.mp3.mp4` | ALL-370, ALL-298 | 141.4 | mp3 | 7523 | `12b1fa521873` | `2016-02-25T08:29:11+11:00` |
| `ffmpeg-fate` | `FLCL_Ending_My-short.wav` | ALL-370 | 64.0 | wmav2 | 8175 | `cd14eacaddae` | `2017-04-24T08:11:48+10:00` |
| `ffmpeg-fate` | `w64-pcm16.w64` | ALL-370 | 36.7 | pcm_s16le | 1701 | `75090bfd5d74` | `2008-05-13T14:14:27+10:00` |
| `ffmpeg-fate` | `2.0_32-bit_float.wv` | ALL-370, ALL-249 | 635.6 | wavpack | 23933 | `b0803acfc432` | `2012-02-25T04:23:32+11:00` |
| `ffmpeg-fate` | `caf-pcm16.caf` | ALL-370 | 40.6 | pcm_s16be | 1701 | `fc175563cca1` | `2008-05-13T14:14:26+10:00` |
| `ffmpeg-fate` | `Beethovens_9th-1_small.wma` | ALL-370 | 97.7 | wmapro | 2642 | `1d5a3b307d48` | `2010-07-22T08:32:37+10:00` |
| `ffmpeg-fate` | `streaming_CBR-7K.wma` | ALL-370 | 13.3 | wmavoice | 16499 | `049a5a4c758b` | `2010-07-21T06:47:39+10:00` |
| `ffmpeg-fate` | `test_tones_small.aea` | ALL-370 | 97.7 | atrac1 | 2684 | `7e08012f297f` | `2010-07-16T19:34:35+10:00` |
| `ffmpeg-fate` | `mc_sich_at3_105_small.wav` | ALL-370 | 48.8 | atrac3 | 3815 | `5640a39b7afd` | `2010-07-16T19:41:57+10:00` |
| `ffmpeg-fate` | `sonateno14op27-2-cut.aa3` | ALL-370 | 100.0 | atrac3p | 16798 | `286be6541a31` | `2015-04-11T06:32:40+10:00` |
| `ffmpeg-fate` | `demo11_02_partial.ast` | ALL-370, ALL-360 | 236.7 | adpcm_afc | 60242 | `32993aa1216a` | `2012-11-23T22:42:40+11:00` |
| `ffmpeg-fate` | `loz-mm-mikau.bcstm` | ALL-370 | 78.3 | adpcm_thp_le | 2180 | `a2a1a7be0c52` | `2015-06-18T17:57:04+10:00` |
| `ffmpeg-fate` | `lozswd_partial.brstm` | ALL-370 | 200.0 | adpcm_thp | 82991 | `5c90dc6ad3e0` | `2012-12-08T05:10:14+11:00` |
| `ffmpeg-fate` | `banjo_48_2_303.qoa` | ALL-370 | 118.9 | qoa | 3138 | `5d6905e6e744` | `2023-12-03T18:20:55+11:00` |
| `ffmpeg-fate` | `evrc.qcp` | ALL-370 | 5.0 | evrc | 4125 | `0fb2eb59d335` | `2015-06-23T20:19:36+10:00` |
| `ffmpeg-fate` | `RA5.0_16kbps_voice_wideband.ra` | ALL-370, ALL-266 | 59.2 | sipr | 30254 | `a6d07ced94f0` | `2017-01-17T11:31:37+11:00` |
| `ffmpeg-fate` | `01-Untitled-partial.oma` | ALL-370 | 512.0 | atrac3 | 31511 | `586a434dcaf5` | `2009-09-27T04:45:52+10:00` |
| `ffmpeg-fate` | `achterba.vqf` | ALL-370 | 293.3 | twinvq | 120094 | `481a27f6ed8f` | `2004-12-15T08:32:23+11:00` |
| `ffmpeg-fate` | `ergon.xwma` | ALL-370 | 156.2 | wmav2 | 20011 | `3e25391489c1` | `2012-01-07T17:41:24+11:00` |
| `ffmpeg-fate` | `master_audio_2.0_24bit.wma` | ALL-370 | 77.2 | wmalossless | 1920 | `a4d6a181944c` | `2016-04-20T23:13:38+10:00` |
| `ffmpeg-fate` | `mpegh_config_change_cicp_2_14_6_lc_baseline_compatible_32kbps.mp4` | ALL-370 | 38.9 | mpegh_3d_audio | 1800 | `e4488fe89c06` | `2025-11-06T10:14:27+11:00` |
| `ffmpeg-fate` | `test_000096.iamf` | ALL-370 | 7531.2 | pcm_s16le | 5021 | `97d2603b8cc2` | `2026-09-11T10:24:52+10:00` |
| `ffmpeg-fate` | `102400samples_qt-lc-aac.m4a` | ALL-370 | 6.9 | aac | 2392 | `1ab0810fb182` | `2012-02-08T01:51:28+11:00` |
| `ffmpeg-fate` | `testvector12.mka` | ALL-370, ALL-303 | 53.4 | opus | 26640 | `d2a089e4e3c8` | `2014-05-15T23:06:47+10:00` |
| `ffmpeg-samples` | `SS2.dvr-ms` | ALL-370, ALL-227 | 514.5 | mpeg2video + ac3 | 344 | `8c8cc5643910` | `2026-11-26T06:37:07+11:00` |
| `ffmpeg-samples` | `md_ogg.ogm` | ALL-370, ALL-241 | 1617.4 | mpeg4 + vorbis | 106440 | `14475de8ba54` | `2026-11-26T06:50:53+11:00` |
| `ffmpeg-samples` | `s2short1.viv` | ALL-370, ALL-244 | 12.4 | siren | 2267 | `6b0e203cb644` | `2026-11-26T06:37:22+11:00` |
| `ffmpeg-samples` | `REC01.act` | ALL-370, ALL-357 | 5.0 | g729 | 4590 | `2ae9ce78d4e3` | `2026-11-26T06:38:04+11:00` |
| `ffmpeg-samples` | `taxis.dvf` | ALL-370, ALL-363 | 82.0 | dvf | - | `724da7d9d10d` | `2026-11-26T06:38:07+11:00` |
| `ffmpeg-samples` | `07011600.MSV` | ALL-370, ALL-367 | 22.0 | msv | - | `6229250af9e5` | `2026-11-26T06:38:09+11:00` |
| `libxmp` | `Gaffeltruck.mod` | ALL-370, ALL-276, ALL-348 | 191.5 | mod | - | `e4b1403321fd` | `2026-11-26T09:04:05+11:00` |
| `libxmp` | `ft2_delay_envelope_on.xm` | ALL-370, ALL-332 | 3.4 | xm | - | `1938b8bd2bae` | `2026-11-26T09:04:07+11:00` |
| `libxmp` | `reverse_it.it` | ALL-370, ALL-333 | 37.0 | it | - | `f383024249b7` | `2026-11-26T09:13:58+11:00` |
| `libxmp` | `s3m_sample_porta.s3m` | ALL-370, ALL-334 | 11.8 | s3m | - | `3591d63fa217` | `2026-11-26T09:04:09+11:00` |
| `libxmp` | `Inertiaload-1.med` | ALL-370, ALL-349 | 8.3 | med | - | `d89a25190e11` | `2026-11-26T09:04:09+11:00` |
| `libxmp` | `stereo.xm` | ALL-370, ALL-332 | 1.8 | xm | - | `27ea9b0296b2` | `2026-11-26T06:37:46+11:00` |
| `libxmp` | `4th_Symmetriad.it` | ALL-370, ALL-333 | 79.9 | it | - | `f2a56492733d` | `2026-11-26T06:37:47+11:00` |
| `libxmp` | `inside_out.s3m` | ALL-370, ALL-334 | 153.9 | s3m | - | `fb9017d4d9c0` | `2026-11-26T06:37:48+11:00` |
| `libxmp` | `sonic_boom.669` | ALL-370, ALL-337 | 227.1 | 669 | - | `6d092abd2ed1` | `2026-11-26T06:37:50+11:00` |
| `libxmp` | `musicind.amf` | ALL-370, ALL-340 | 26.1 | amf | - | `92d357e0bc03` | `2026-11-26T06:37:51+11:00` |
| `libxmp` | `FROZEN.DMF` | ALL-370, ALL-341 | 127.1 | dmf | - | `4e115d56ffe5` | `2026-11-26T06:37:52+11:00` |
| `libxmp` | `thunddrm.far` | ALL-370, ALL-344 | 447.8 | far | - | `ab98b5036272` | `2026-11-26T06:37:53+11:00` |
| `libxmp` | `3d_foot.gdm` | ALL-370, ALL-345 | 96.4 | gdm | - | `0eab32ea6ca5` | `2026-11-26T06:37:54+11:00` |
| `libxmp` | `astaris.imf` | ALL-370, ALL-347 | 523.3 | imf | - | `6c077e739a46` | `2026-11-26T06:37:57+11:00` |
| `libxmp` | `oxygene2.mod` | ALL-370, ALL-348 | 69.4 | mod | - | `19bf105c8d02` | `2026-11-26T06:37:58+11:00` |
| `libxmp` | `Jarre-Like.MED` | ALL-370, ALL-349 | 137.7 | med | - | `d492307e0aaf` | `2026-11-26T06:37:59+11:00` |
| `libxmp` | `OKT.Yes-PartII` | ALL-370, ALL-350 | 133.6 | okt | - | `b21bc4aa594e` | `2026-11-26T06:37:59+11:00` |
| `libxmp` | `SFX.Crockett's_theme` | ALL-370, ALL-351 | 113.3 | sfx | - | `944ecc6cf039` | `2026-11-26T06:38:00+11:00` |
| `libxmp` | `fracture.stm` | ALL-370, ALL-352 | 183.8 | stm | - | `7956887ffdd9` | `2026-11-26T06:38:02+11:00` |
| `libxmp` | `cybocult.ult` | ALL-370, ALL-353 | 323.2 | ult | - | `0a1c7e1b0d33` | `2026-11-26T06:38:03+11:00` |
| `kodi-samples` | `HDR10+_Sample_Video.webm` | ALL-370, ALL-324 | 6290.2 | vp9 | 12479 | `6a0c47264295` | `2026-11-26T09:25:43+11:00` |
| `kodi-samples` | `305_24p.mp4` | ALL-370 | 6724.0 | h264 + aac | 60000 | `be1770ed733c` | `2026-11-26T09:26:29+11:00` |
| `kodi-samples` | `3D_LR_Pattern.mkv` | ALL-370 | 106769.9 | h264 + pcm_s16le | 249916 | `e650f2c51a73` | `2026-11-26T09:26:57+11:00` |
| `pixeltools` | `cea708_dtv.mpg` | ALL-370, ALL-321 | 3960.7 | mpeg2video + mp2 | 5005 | `b925f41aa9d7` | `2026-11-26T12:59:18+11:00` |
