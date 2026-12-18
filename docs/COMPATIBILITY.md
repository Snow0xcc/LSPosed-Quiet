# LSPosed-Quiet 兼容性说明

本 fork 基于 LSPosed v1.9.2，使用 libxposed API `100`。

## 允许的模块
- 旧版 `de.robv.android.xposed.*` legacy Xposed 模块
- 基于 libxposed API 100 的模块（构造器 `(XposedInterface, ModuleLoadedParam)`）

## 已知不兼容的模块
- `io.github.k7767c.zen`（新版 libxposed API）
- `io.github.harrysuta.gclean`（新版 libxposed API）
- `com.tsng.hidemyapplist` 3.8.3（新版 libxposed API；加载失败）
  - 请使用 **3.8 / 3.6.1 / 3.5 / 3.3** 或更早的 legacy 版本

## 框架共存
- 本 fork 的模块 id 为 `zygisk_lsposed`，管理器为 `org.lsposed.manager`
- 不要同时安装 Vector 或另一套 LSPosed；否则模块 id/守护进程/管理器冲突

## 仓库数据刷新
- 手动：GitHub Actions → `Refresh module repo snapshot` → Run workflow
- 本地：`python3 scripts/refresh_repo.py`
- 数据源：`https://modules.lsposed.org/module-list/<n>.json`
