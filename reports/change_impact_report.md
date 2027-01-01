# 变更影响报告

- 生成时间：2027-01-02 06:26:22 +0800
- 变更识别模式：git diff HEAD~1..HEAD (committed-change mode)

## 本次修改文件

- `Android/branches.json`
- `Release/Android/branches.json`
- `Release/Module.sgmodule`
- `Release/Modules/bilibili.sgmodule`
- `Release/Modules/i-qi-yi-video.sgmodule`
- `Release/Modules/ku-gou.sgmodule`
- `Release/Modules/zhihu.sgmodule`
- `Release/Ronghemokuai.sgmodule`
- `Release/Stable/Module.sgmodule`
- `Release/Stable/Ronghemokuai.sgmodule`
- `Release/checksums.json`
- `Release/checksums.txt`
- `Ronghemokuai.sgmodule`
- `Scripts/generated/fusion-script-bundle.js`
- `Scripts/generated/fusion-script-bundle.manifest.json`
- `reports/android_rules_report.md`
- `reports/app_cleaner_active_report.md`
- `reports/app_source_validation_report.md`
- `reports/app_status_matrix.md`
- `reports/automated_quality_evidence.md`
- `reports/automation_gap_report.md`
- `reports/automation_status_report.md`
- `reports/build_summary.json`
- `reports/build_summary.md`
- `reports/candidate_security_score_report.md`
- `reports/change_impact_report.md`
- `reports/domestic_app_connectivity_audit.md`
- `reports/false_positive_review_report.md`
- `reports/mitm_optimization_report.json`
- `reports/mitm_optimization_report.md`
- `reports/mitm_reject_risk_ledger.md`
- `reports/mitm_scope_report.md`
- `reports/module_budget_report.json`
- `reports/module_budget_report.md`
- `reports/module_factory_diff_report.md`
- `reports/module_factory_report.md`
- `reports/module_integrity_report.md`
- `reports/multi_release_report.md`
- `reports/platform_compatibility_matrix.md`
- `reports/profile_validation_report.md`
- `reports/protected_traffic_ledger.md`
- `reports/reject_risk_report.md`
- `reports/remote_rule_syntax_report.md`
- `reports/report_encoding_report.md`
- `reports/report_freshness_report.md`
- `reports/repository_health_report.md`
- `reports/rule_overlap_report.md`
- `reports/script_aggregation_report.md`
- `reports/script_aggregation_validation_report.md`
- `reports/script_bundle_sandbox_report.md`
- `reports/script_inventory_report.md`
- `reports/upstream_provenance_report.md`
- `reports/upstream_risk_gate_report.md`
- `reports/workflow_health_report.md`

## 新增文件

- 无

## 删除文件

- 无

## 修改文件

- `Android/branches.json`
- `Release/Android/branches.json`
- `Release/Module.sgmodule`
- `Release/Modules/bilibili.sgmodule`
- `Release/Modules/i-qi-yi-video.sgmodule`
- `Release/Modules/ku-gou.sgmodule`
- `Release/Modules/zhihu.sgmodule`
- `Release/Ronghemokuai.sgmodule`
- `Release/Stable/Module.sgmodule`
- `Release/Stable/Ronghemokuai.sgmodule`
- `Release/checksums.json`
- `Release/checksums.txt`
- `Ronghemokuai.sgmodule`
- `Scripts/generated/fusion-script-bundle.js`
- `Scripts/generated/fusion-script-bundle.manifest.json`
- `reports/android_rules_report.md`
- `reports/app_cleaner_active_report.md`
- `reports/app_source_validation_report.md`
- `reports/app_status_matrix.md`
- `reports/automated_quality_evidence.md`
- `reports/automation_gap_report.md`
- `reports/automation_status_report.md`
- `reports/build_summary.json`
- `reports/build_summary.md`
- `reports/candidate_security_score_report.md`
- `reports/change_impact_report.md`
- `reports/domestic_app_connectivity_audit.md`
- `reports/false_positive_review_report.md`
- `reports/mitm_optimization_report.json`
- `reports/mitm_optimization_report.md`
- `reports/mitm_reject_risk_ledger.md`
- `reports/mitm_scope_report.md`
- `reports/module_budget_report.json`
- `reports/module_budget_report.md`
- `reports/module_factory_diff_report.md`
- `reports/module_factory_report.md`
- `reports/module_integrity_report.md`
- `reports/multi_release_report.md`
- `reports/platform_compatibility_matrix.md`
- `reports/profile_validation_report.md`
- `reports/protected_traffic_ledger.md`
- `reports/reject_risk_report.md`
- `reports/remote_rule_syntax_report.md`
- `reports/report_encoding_report.md`
- `reports/report_freshness_report.md`
- `reports/repository_health_report.md`
- `reports/rule_overlap_report.md`
- `reports/script_aggregation_report.md`
- `reports/script_aggregation_validation_report.md`
- `reports/script_bundle_sandbox_report.md`
- `reports/script_inventory_report.md`
- `reports/upstream_provenance_report.md`
- `reports/upstream_risk_gate_report.md`
- `reports/workflow_health_report.md`

## 影响的模块层

- Other
- README/docs
- Scripts

## 可能影响的 App

- YouTube
- 知乎
- Bilibili
- 微博
- 酷安
- 淘宝
- 闲鱼
- 拼多多
- 滴滴
- 12306
- Reddit

## 风险判断

- 是否涉及脚本：是
- 是否涉及 MITM：是
- 是否涉及 Body Rewrite：是
- 是否涉及远程规则源：是
- 是否需要测试 YouTube：是
- 是否需要测试知乎：是
- 是否需要测试登录/支付/验证码：是

## 回滚建议

- 优先回滚最近一次提交。
- 若主模块导入异常，优先回滚最近一次 Fusion 输出提交。
- 回滚后运行 `build_module.py --build --profile fusion`、`factory_finalize.py --sync-root`、`validate_repository.py` 和 `repository_health_check.py`。
