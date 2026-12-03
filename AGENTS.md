# test-materials 提交惯例

本仓库采用 Git 保存脚本、清单和原创小样本，GitHub Releases 保存大型完整素材的方式。提交和推送前必须先阅读本文件、`README.md` 和 `.gitignore`。即使用户要求“全部提交”或批量处理多个仓库，也要先按此惯例判断新增文件的存储位置。

## 提交前检查

- 先运行 `git status --short --untracked-files=all`，检查新增文件的用途、大小和整个素材目录的总量；不能仅凭单文件未达到 GitHub 大文件限制就提交。
- Git 保留生成与下载脚本、测试定义、来源和许可记录、校验清单、说明文档及少量原创小样本。
- 大批生成素材、下载的视频与字幕、上游素材副本、数据集、生成索引和 Release 分卷放入 Release。新增素材目录时先补 `.gitignore`，再暂存文件；不要直接用 `git add --all` 收入尚未分类的素材。
- `subtitle-sync/embedded/`、`subtitle-sync/subtitles/`、`subtitle-sync/videos/` 和 `subtitle-sync/generated-index.json` 必须保持忽略；本地生成文件应保留，Git 只保存该素材包的说明和发布校验清单。
- 提交前检查 `git diff --cached --stat` 和 `git diff --cached --numstat`，确认没有误暂存大型二进制或整批生成素材，并运行 `git diff --cached --check`。

## 发布素材

- 使用 `tools/pack_release.py` 在仓库外打包，默认每卷最多 1 GiB；发布逐文件和逐分卷 SHA-256 清单及 `SHA256SUMS`。
- 新素材包使用独立、带版本号的 Release 和对应的 Git 清单；保持已有固定快照及附件不变。字幕同步素材的操作命令见 `subtitle-sync/README.md`。
- 发布前在独立目录完整恢复并校验；发布时核对远端附件大小和 SHA-256，确保发布清单与 Git 中的清单一致。
- 意外提交大文件时，普通删除提交不能清除历史中的数据。检查是否已推送及是否有人追加提交，再根据用户授权修复历史；需要强制更新时使用精确旧提交约束的 `--force-with-lease`。
