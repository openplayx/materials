# 字幕同步测试素材

此目录保存 `package-media` 字幕同步测试的生成素材。Git 只保存本说明和 `release-manifest.json`；视频、字幕、内嵌字幕及生成索引保存在 [subtitle-sync-v1 Release](https://github.com/openplayx/test-materials/releases/tag/subtitle-sync-v1) 的分卷附件中。

## 恢复

在 `materials` 仓库根目录执行，需要 GitHub CLI 和 Python 3.12+：

```sh
python3 tools/restore_release.py --tag subtitle-sync-v1 \
  --manifest subtitle-sync/release-manifest.json \
  --cache .release-cache/subtitle-sync-v1 --group subtitle-sync
```

恢复时验证每个分卷及每个文件的 SHA-256。该快照独立于 `materials-v1`，不会替换原有完整素材快照。

## 来源与生成

生成脚本和测试定义位于同级 `package-media` 仓库：

- `tool/generate_subtitle_sync_assets.py`
- `formats/subtitle-sync-tests.json`

从 `materials` 根目录重新生成：

```sh
python3 ../package-media/tool/generate_subtitle_sync_assets.py --out subtitle-sync
```

`generated-index.json` 是生成时的运行记录，可能包含生成机器的绝对路径；发布清单使用相对路径，恢复不依赖这些绝对路径。

## 发布新快照

在仓库外生成分卷，更新本目录清单：

```sh
python3 tools/pack_release.py --group subtitle-sync \
  --manifest subtitle-sync/release-manifest.json \
  --out /tmp/openplayx-subtitle-sync-release
```

默认每卷最多 1 GiB。将输出的 `subtitle-sync.tar.part*`、`release-manifest.json` 和 `SHA256SUMS` 上传至对应的新 Release，并同时更新 Git 中的清单、版本说明和恢复命令。
