#!/usr/bin/env bash
# 发布后通知搜索引擎重新抓取。用法：
#   tools/seo-ping.sh https://zhengzhong.tech/ https://zhengzhong.tech/services/fulfillment/
# 不带参数时推送 sitemap.xml 里的全部网址。
# 百度推送需要先设置环境变量 BAIDU_PUSH_TOKEN（在百度搜索资源平台「API 提交」页获取，不要写进仓库）。
set -euo pipefail
HOST="zhengzhong.tech"
INDEXNOW_KEY="ccf27575e5df3caf299304dcdc83d927"
cd "$(dirname "$0")/.."
if [ "$#" -gt 0 ]; then URLS=("$@"); else
  URLS=(); while IFS= read -r u; do URLS+=("$u"); done < <(grep -o '<loc>[^<]*' sitemap.xml | sed 's/<loc>//')
fi
printf '%s\n' "${URLS[@]}" > /tmp/zz-urls.txt
echo "共 ${#URLS[@]} 个网址"

# IndexNow（Bing 等）
json=$(python3 -c 'import json,sys;u=[l.strip() for l in open("/tmp/zz-urls.txt") if l.strip()];print(json.dumps({"host":sys.argv[1],"key":sys.argv[2],"keyLocation":"https://%s/%s.txt"%(sys.argv[1],sys.argv[2]),"urlList":u}))' "$HOST" "$INDEXNOW_KEY")
curl -sS -o /dev/null -w 'IndexNow: HTTP %{http_code}\n' -H 'Content-Type: application/json; charset=utf-8' -d "$json" https://api.indexnow.org/indexnow

# 百度普通收录 API
if [ -n "${BAIDU_PUSH_TOKEN:-}" ]; then
  curl -sS -H 'Content-Type: text/plain' --data-binary @/tmp/zz-urls.txt "http://data.zz.baidu.com/urls?site=https://$HOST&token=$BAIDU_PUSH_TOKEN"; echo
else
  echo "未设置 BAIDU_PUSH_TOKEN，跳过百度推送"
fi
