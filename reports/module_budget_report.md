# Fusion Module Complexity Budget

- Generated at: `2026-12-31T17:07:15.444094Z`
- Status: `passed`
- Scope: generated Fusion complexity only; this validator does not rewrite module content.
- Module bytes: `2886181` / `3500000`
- Module lines: `2783` / `3300`
- Active lines: `2775`
- MITM tokens: `1188` / `1500`
- MITM wildcards: `33` / `60`

## Section Budgets

| Section | Active | Budget |
|---|---:|---:|
| `Rule` | 1201 | 1500 |
| `URL Rewrite` | 40 | 80 |
| `Header Rewrite` | 1 | 20 |
| `Body Rewrite` | 1447 | 1800 |
| `Map Local` | 37 | 80 |
| `Script` | 41 | 70 |
| `MITM` | 1 | 2 |

## Longest Active Lines

| Line | Section | Characters | Exception | SHA-256 | Prefix |
|---:|---|---:|---|---|---|
| 2706 | `Map Local` | 2269910 | `xiaojukeji-charge-map-local` | `1130e43c8c29` | `(?:^https://am\.didistatic\.com/static/am/cf-terminal/epower/epower-thanos-app/\d+\.\d+\.\d+/pages/people/index\.js$) da` |
| 2180 | `Body Rewrite` | 29975 | `-` | `150840c15f2a` | `http-response-jq (?:^https?:\/\/open-cms-api\.quark\.cn\/open-cms\?) 'delpaths([["result","cms_homepage_push_banner_conf` |
| 2783 | `MITM` | 22410 | `-` | `79e028772f57` | `hostname = %APPEND% youtubei.googleapis.com,acs.m.goofish.com,acs.m.taobao.com,afd.baidu.com,aiqicha.baidu.com,alsc-buy2` |
| 1245 | `URL Rewrite` | 5999 | `-` | `fd304722760f` | `(?:^https://(webboot\.zhangyue\.com\|ih2\.ireader\.com)/zyboot/activity/mytab\?)\|(?:^https://(webboot\.zhangyue\.com\|ih2\` |
| 1240 | `URL Rewrite` | 5998 | `-` | `3c62a94e160c` | `(?:^https?:\/\/userapi\.qiekj\.com\/integralRecord\/integralDailStatistics$)\|(?:^https?:\/\/userapi\.qiekj\.com\/local-l` |
| 1248 | `URL Rewrite` | 5993 | `-` | `61366dc2a55c` | `(?:^https://acs\.m\.taobao\.com/gw/mtop\.fliggy\.crm\.screen\.predict/)\|(?:^https://acs\.m\.taobao\.com/gw/mtop\.fliggy\` |
| 1225 | `URL Rewrite` | 5992 | `-` | `5bf53f7b6cb6` | `(?:^https?://gurd\.snssdk\.com/src/server/v3/package)\|(?:^https?://.+\.byteimg.com/tos-cn-i-1yzifmftcy/(.+)-jpeg\.jpeg)\|` |
| 1241 | `URL Rewrite` | 5987 | `-` | `e1f42522e8b5` | `(?:^https?:\/\/wx\.maoyan\.com\/maoyansh\/myshow\/ajax\/recommend\/performances)\|(?:^https?:\/\/wxs-weixin\.sd\.zhumangg` |
| 1247 | `URL Rewrite` | 5987 | `-` | `c0df5f9c00a2` | `(?:^https://magev6\.if\.qidian\.com/argus/api/v1/booksearch/hotWords\?)\|(?:^https://magev6\.if\.qidian\.com/argus/api/v1` |
| 1231 | `URL Rewrite` | 5984 | `-` | `cb7db3b7e049` | `(?:^https?:\/\/(webboot\.zhangyue\.com\|ih2\.ireader\.com)\/zybk\/api\/pop\/index\?)\|(?:^https?:\/\/(webboot\.zhangyue\.c` |

## Errors

- None
