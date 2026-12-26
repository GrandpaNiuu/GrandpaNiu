# Daily Invalid Rule Audit Report

- 日期：2026-12-27
- 模块总行数：2779
- 扫描到的外部链接数量：56
- 正常链接数量：48
- 当天失败链接数量：8
- [Rule] 存在：yes
- [Script] 存在：yes
- [MITM] 存在：yes
- update-url 是否正确：yes
- Spotify 核心检查结果：pass
- YouTube 核心检查结果：pass

本阶段只审计生成产物，不直接修改模块；源文件修复由 audit_repair_invalid_sources.py 在构建前完成。

## 连续失败 2 天的链接
- 无

## 连续失败 3 天及以上的链接
- 无

## 本阶段直接注释的链接（应始终为空）
- 无

## 本阶段直接替换的链接（应始终为空）
- 无

## 受保护但失败的链接
- `https://raw.githubusercontent.com/Maasea/sgmodule/master/Script/Youtube/youtube.response.js - PROTECTED_FAILED_NEEDS_MANUAL_CONFIRMATION`
- `https://raw.githubusercontent.com/zirawell/R-Store/main/Res/Scripts/AntiAd/yunda.js - PROTECTED_FAILED_NEEDS_MANUAL_CONFIRMATION`
- `https://raw.githubusercontent.com/app2smile/rules/master/js/vgtime.js - PROTECTED_FAILED_NEEDS_MANUAL_CONFIRMATION`

## 需要人工确认的链接
- 无

## 当天失败明细
- `https://raw.githubusercontent.com/217heidai/adblockfilters/main/rules/adblocksurge.list (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/Maasea/sgmodule/master/Script/Youtube/youtube.response.js (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/zirawell/R-Store/main/Res/Scripts/AntiAd/yunda.js (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/GrandpaNiuu/GrandpaNiu/main/Scripts/zhihu-enhance.js (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/kokoryh/Sparkle/refs/heads/master/dist/bilibili.protobuf.request.js (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/kokoryh/Sparkle/refs/heads/master/dist/bilibili.json.js (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/kokoryh/Sparkle/refs/heads/master/dist/bilibili.protobuf.response.js (HTTP 503 HTTP 503)`
- `https://raw.githubusercontent.com/app2smile/rules/master/js/vgtime.js (HTTP 503 HTTP 503)`

## 不执行删除的说明
- 最终模块是生成产物，本脚本不会直接注释、替换或删除其中的行。
- 自动修复必须先修改 Rules、Rewrite、Scripts 或远程源登记，再由 Builder 重新生成产物。
- 自动删除被禁用；低风险、确认无替代且连续多日失效的内容也需要人工确认后再处理。
- Spotify、YouTube、核心远程规则源和主模块地址即使失败也只报告，不自动注释或删除。
