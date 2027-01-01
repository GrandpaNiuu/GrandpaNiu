# 变更影响报告

- 生成时间：2027-01-01 13:27:05 +0800
- 变更识别模式：git diff HEAD~1..HEAD (committed-change mode)

## 本次修改文件

- `.github/workflows/daily-audit-and-repair.yml`
- `.github/workflows/daily-invalid-source-repair.yml`
- `.github/workflows/daily-module-update.yml`
- `.github/workflows/daily-schedule-watchdog.yml`
- `.github/workflows/module-factory-build.yml`
- `.github/workflows/pages-deploy.yml`
- `.github/workflows/pr-ci.yml`
- `.github/workflows/repository-health.yml`
- `.github/workflows/scheduled-module-update.yml`
- `.github/workflows/upstream-app-module-sync.yml`
- `.github/workflows/upstream-collect.yml`

## 新增文件

- 无

## 删除文件

- 无

## 修改文件

- `.github/workflows/daily-audit-and-repair.yml`
- `.github/workflows/daily-invalid-source-repair.yml`
- `.github/workflows/daily-module-update.yml`
- `.github/workflows/daily-schedule-watchdog.yml`
- `.github/workflows/module-factory-build.yml`
- `.github/workflows/pages-deploy.yml`
- `.github/workflows/pr-ci.yml`
- `.github/workflows/repository-health.yml`
- `.github/workflows/scheduled-module-update.yml`
- `.github/workflows/upstream-app-module-sync.yml`
- `.github/workflows/upstream-collect.yml`

## 影响的模块层

- Workflows

## 可能影响的 App

- 待人工确认

## 风险判断

- 是否涉及脚本：否
- 是否涉及 MITM：否
- 是否涉及 Body Rewrite：否
- 是否涉及远程规则源：否
- 是否需要测试 YouTube：按需
- 是否需要测试知乎：按需
- 是否需要测试登录/支付/验证码：按需

## 回滚建议

- 优先回滚最近一次提交。
- 若主模块导入异常，优先回滚最近一次 Fusion 输出提交。
- 回滚后运行 `build_module.py --build --profile fusion`、`factory_finalize.py --sync-root`、`validate_repository.py` 和 `repository_health_check.py`。
