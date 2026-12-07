// 从 price/app.js 读取价格数据（唯一数据源），输出 JSON，供生成静态价目表使用。
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const src = fs.readFileSync(path.join(__dirname, "..", "price", "app.js"), "utf8");
const cut = src.indexOf("let activeStep");
if (cut < 0) throw new Error("price/app.js 结构变化，找不到 let activeStep");
const code = src.slice(0, cut) + "\n;({pricing, fulfillmentStoragePrices, fulfillmentMaterialGroups, fulfillmentAddonIds:[...fulfillmentAddonIds]});";
const out = vm.runInNewContext(code, { document: { getElementById: () => null } });
// 计算器里的「服务说明和规则说明」文字
const r = src.match(/const rules = (\{[\s\S]*?\n  \});/);
if (!r) throw new Error("找不到 rules 规则文字");
out.rules = vm.runInNewContext("(" + r[1] + ")");
process.stdout.write(JSON.stringify(out, null, 2));
