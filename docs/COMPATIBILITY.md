# LSPosed-Quiet 兼容性说明

本 fork 基于 LSPosed v1.9.2，使用 libxposed API `100`。

## 允许的模块
- 旧版 `de.robv.android.xposed.*` legacy Xposed 模块，且**不依赖需要 system_server 可执行 apk_data_file 的原生库**
- 基于 libxposed API 100 的模块（构造器 `(XposedInterface, ModuleLoadedParam)`）

## 已知不兼容的模块

### 新版 libxposed API
- `io.github.k7767c.zen`
- `io.github.harrysuta.gclean`
- `com.tsng.hidemyapplist` 3.8.3 —— `Failed to load class XposedEntry` / `NoSuchMethodException`

### 原生库被 SELinux 拒绝
- `com.tsng.hidemyapplist` 3.8 / 3.6.1 / 3.5 / 3.3 —— dex 是 legacy API，但 APK 带 `libhmahook.so`。
  `system_server` 对 `apk_data_file` 的 `execute` 被 SELinux 拒绝：
  ```
  avc: denied { execute } ... scontext=u:r:system_server:s0 tcontext=u:object_r:apk_data_file:s0
  UnsatisfiedLinkError: dlopen failed: couldn't map ".../base.apk!/lib/arm64-v8a/libhmahook.so"
  ```
  HMA 会显示已加载、hook 已安装，但实际不生效。**不要仅凭 dex 里的 API 类判断兼容性。**

### HMA 可用版本
- **3.2**：无原生库，纯 Java hook，已验证可用。

## 更换 HMA 来源的注意事项
HMA 的数据目录名 `/data/system/hide_my_applist_<hash>/` 由 APK 签名哈希生成。
不同来源（设备预装、仓库下载、第三方构建）的同一版本号，签名可能不同，会指向不同目录，
表现为 `Config file not found` 并使用空配置。更换前必须备份 `config.json`，更换后手动迁移到新目录。

## 框架共存
- 本 fork 的模块 id 为 `zygisk_lsposed`，管理器为 `org.lsposed.manager`
- 不要同时安装 Vector 或另一套 LSPosed；否则模块 id/守护进程/管理器冲突

## 仓库数据刷新
- 手动：GitHub Actions → `Refresh module repo snapshot` → Run workflow
- 本地：`python3 scripts/refresh_repo.py`
- 数据源：`https://modules.lsposed.org/module-list/<n>.json`
