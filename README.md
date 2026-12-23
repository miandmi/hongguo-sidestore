# 红果独立版 SideStore 订阅源

本仓库独立维护，与[上游项目](https://github.com/OOIUa/hongguo-ios)无隶属关系。仅提供元数据，IPA 从原作者 GitHub Releases 下载。

在 SideStore 的 Sources 页面点击 +，粘贴下列地址之一。两个源使用同一应用标识，请只添加一个。

- [正式版](https://raw.githubusercontent.com/miandmi/hongguo-sidestore/main/stable.json)
- [含测试版](https://raw.githubusercontent.com/miandmi/hongguo-sidestore/main/beta.json)

测试版以包内版本号显示，请查看更新说明确认发布标签。安装前请备份重要数据。订阅源刷新、安装新版本和续签是三个独立操作。

[定时任务](https://github.com/miandmi/hongguo-sidestore/actions/workflows/update.yml)每六小时检查上游 distribution/source.json。脚本核对下载地址、大小、SHA-256、应用标识和构建号。校验失败时保留已发布的订阅。校验只能确认与上游元数据一致，不能保证应用安全。
