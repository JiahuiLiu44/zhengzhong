"""English answer page: How to choose a U.S. fulfillment warehouse (10-point checklist)."""
import html as h

LANG = "en"
PATH = "/en/guides/how-to-choose-us-warehouse/"
ZH_PATH = "/guides/how-to-choose-us-warehouse/"
ALTERNATES = [("zh-CN", ZH_PATH), ("en", PATH), ("en-US", PATH), ("x-default", ZH_PATH)]
HEADER_REPLACE = [('href="/services/fulfillment/" lang="zh-CN"', f'href="{ZH_PATH}" lang="zh-CN"')]
TITLE = "How to Choose a U.S. Fulfillment Warehouse: 10-Point Checklist | Zhengzhong Fulfillment"
H1 = "How to choose a U.S. fulfillment warehouse: a 10-point checklist"
SHORT = "How to choose a U.S. warehouse"
CARD = "10-point checklist"
LLMS_NOTE = "10 questions to ask a U.S. 3PL, with Zhengzhong Fulfillment's own answers"
DESC = "Ten things to check before choosing a U.S. fulfillment warehouse (3PL): location, owned vs. partner sites, billing units, small-volume tiers, tier thresholds, storage fees, system integration, processing time, special goods and value-added services. Each point includes a question to ask and Zhengzhong Fulfillment's answer."
UPDATED = "2026-12-08"
PUBLISHED = "2026-12-08"

ITEMS = [
    ("Where is the warehouse, and which address receives your goods?",
     "Location sets the distance from your port of entry and the last-mile zones you can reach. City markers on a website map are not receiving addresses; get a confirmed receiving site and appointment rules before shipping.",
     "Which warehouse address will receive this shipment, and what are the receiving hours and appointment rules?",
     "Two company-operated warehouses in Delaware, plus partner warehouses in Kansas City and Los Angeles. The receiving site and appointment requirements are confirmed for each shipment."),
    ("Is it a company-operated or a partner warehouse?",
     "A company-operated site is staffed and run by the provider itself; a partner site is run by a third party, so issues pass through one more party. Both can work, but you should know which one holds your inventory.",
     "Will my goods sit in your own warehouse or a partner's, and who reconciles discrepancies?",
     "The two Delaware sites are company-operated; Kansas City and Los Angeles are partner warehouses. The quote states where your goods will be handled."),
    ("What unit is each fee charged in, and what is billed separately?",
     "A common mistake is reading a per-order handling fee as an all-in price per order. Order handling, extra items, receiving, storage, packaging materials and last-mile shipping usually each have their own unit.",
     "Please quote order handling, extra items, receiving, storage, materials and last-mile shipping separately, with the billing unit for each.",
     "Order handling is per order ($0.80 for general goods at 0–1 kg and 0–49 orders/day), extra items $0.30 each, receiving per carton ($0–$2), storage per cubic meter per day, materials per piece, and last-mile shipping quoted separately. All rates are on the full price list."),
    ("Can they handle small volumes while you test products?",
     "During product testing you may ship a few to a few dozen orders a day. Some warehouses set minimum volumes or monthly fees.",
     "Can you take fewer than 50 orders a day? Is there a minimum volume, monthly fee or setup fee?",
     "There is a separate testing tier for 0–49 orders/day: $0.80 per order for general goods at 0–1 kg. Any other conditions are confirmed by the team."),
    ("How are volume tier thresholds applied?",
     "Whether exactly 50, 100 or 500 orders falls into the lower or higher tier changes your per-order rate.",
     "If my daily volume lands exactly on a tier boundary, which tier applies?",
     "The higher tier applies: exactly 50 orders falls into 50–99, 100 into 100–499, and 500 into 500+."),
    ("How is storage charged, and is there a free period?",
     "For slow-moving products, storage can cost more than handling. Ask whether storage is billed by volume or by pallet, by day or by month, and how it rises with inventory age.",
     "What unit is storage billed in? How many days are free, and what does each age tier cost after that?",
     "Storage is tiered by inventory age: free for 0–30 days, $0.60 per cubic meter per day for 31–90 days, rising with age to $2.00 per cubic meter per day after 365 days."),
    ("How does order data reach the warehouse?",
     "Whether orders flow into the warehouse system automatically decides how much manual work you do each day and whether tracking returns to your store.",
     "Which WMS do you use? Can it connect to my store or ERP, and how is tracking sent back?",
     "Lingxing WMS is the main system, with Jifeng also supported, matched to each client's workflow. Integration method and access are confirmed per client."),
    ("What is the order processing time?",
     "\"Same-day shipping\" and \"processed within 24 hours\" mean different things. Ask about business days and cut-off times.",
     "What is your order processing time? Is it counted in business days, and what is the daily cut-off?",
     "Order processing time is 24 hours (business days). Special channels, exceptions and quote-on-request items are confirmed by the team."),
    ("Can they accept special goods?",
     "Batteries, liquids, oversized or sensitive goods have different acceptance rules at each warehouse. Ticking \"sensitive goods\" in a quote tool does not mean the goods are accepted.",
     "Which goods category does my product fall into? Can you accept it, and is there a surcharge?",
     "Sensitive goods add $0.10 per order in the matching tier. Acceptance is confirmed after you share product details."),
    ("Are value-added service prices published, and is the quote confirmed in writing?",
     "Returns, relabeling, photos and disposal are only needed when something goes wrong, so get the price list up front. The final scope should be confirmed in writing.",
     "Please send your full value-added service price list and confirm the agreed scope and rates in writing.",
     "Value-added service rates are on the public price list, for example photos $1 each, FBA relabeling/label covering $1 each, and disposal $1/kg with no minimum. The online estimator produces a quote summary you can confirm with the team in writing."),
]

FAQ = [
    ("What should I ask a U.S. fulfillment warehouse first?", "Start with three things: where your goods will actually be stored (company-operated or partner site), the billing unit of each fee, and whether your daily order volume is accepted. These decide whether quotes from different providers can be compared."),
    ("Does a warehouse's per-order price include last-mile shipping?", "Usually not. In-warehouse order handling and last-mile shipping are separate charges, and extra items, receiving, storage and materials are often billed separately too. Line up quotes item by item in the same units."),
    ("Is a U.S. warehouse worth it for a few orders a day?", "It can be, if the warehouse has a small-volume tier and no high monthly fee. At Zhengzhong Fulfillment, 0–49 orders/day is a separate testing tier, at $0.80 per order for general goods at 0–1 kg."),
    ("Company-operated or partner warehouse: which is better?", "Each has a role. A company-operated site keeps staff and processes under the provider's direct control; partner sites extend coverage. What matters is that the quote says where your goods are and who is responsible for discrepancies."),
    ("What is notable about a Delaware warehouse?", "Delaware is close to the densely populated U.S. Northeast. Delaware has no state or local sales tax; other taxes and destination rules may still apply and are determined by the actual transaction."),
]


def render():
    short = ["Location", "Owned vs. partner", "Billing units", "Small volumes", "Tier thresholds", "Storage", "Integration", "Processing time", "Special goods", "Services & written terms"]
    toc = "".join(f'<a href="#item{i+1}">{h.escape(t)}</a>' for i, t in enumerate(short))
    summary_rows = "".join(f'<tr><th scope="row">{i+1}. {h.escape(t)}</th><td>{h.escape(z)}</td></tr>' for i, (t, _, _, z) in enumerate(ITEMS))
    items = "".join(f'''
      <section id="item{i+1}">
        <h2>{i+1}. {h.escape(t)}</h2>
        <p>{h.escape(why)}</p>
        <p><strong>Ask:</strong> "{h.escape(ask)}"</p>
        <p><strong>Zhengzhong Fulfillment's answer:</strong> {h.escape(ans)}</p>
      </section>''' for i, (t, why, ask, ans) in enumerate(ITEMS))
    faq = "".join(f"<details><summary>{h.escape(q)}</summary><p>{h.escape(a)}</p></details>" for q, a in FAQ)
    return f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span aria-hidden="true">/</span><a href="/en/services/fulfillment/">U.S. order fulfillment</a><span aria-hidden="true">/</span><span aria-current="page">{SHORT}</span></nav>
    <div class="eyebrow">Warehouse guide · Fulfillment</div>
    <h1>{H1}</h1>
    <p class="lead">Before choosing a U.S. fulfillment warehouse (3PL), check 10 things: location, company-operated vs. partner sites, billing units, small-volume tiers, tier thresholds, storage fees, system integration, processing time, special goods and value-added service prices. The most common mistake is reading an in-warehouse per-order handling fee as an all-in price that includes last-mile shipping. Each point below gives a question you can send to any provider, plus Zhengzhong Fulfillment's own answer for comparison.</p>
    <div class="actions"><a class="button" href="#summary">See the summary table</a><a class="button secondary" href="/en/price/">Get an estimate</a></div>
  </div></div>
  <nav class="jump-links" aria-label="On this page"><div class="container"><a href="#summary">Summary</a>{toc}<a href="#faq">FAQ</a></div></nav>
  <div class="container content">
    <article>
      <section id="summary">
        <h2>The 10 checks at a glance</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="The 10 checks at a glance"><table class="guide-table"><thead><tr><th scope="col">Check</th><th scope="col">Zhengzhong Fulfillment's answer</th></tr></thead><tbody>{summary_rows}</tbody></table></div>
      </section>{items}
      <section id="faq" class="faq">
        <h2>Frequently asked questions</h2>
        {faq}
      </section>
      <section id="next">
        <h2>Next step</h2>
        <p>Gather product details, packed weight and dimensions, daily order volume and inbound plans, then send the same questions to each provider. To estimate Zhengzhong Fulfillment's fees, use the <a href="/en/price/">online estimate</a> or contact the team at <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a> (WeChat: zhengzhonghwc).</p>
        <p><small>Updated {UPDATED} · Reviewed by the Zhengzhong Fulfillment operations team (Henan Zhengzhong Technology Co., Ltd.). Prices are in-warehouse unit rates in USD, checked 2026-11-06; final fees are confirmed by the team. <a href="{ZH_PATH}" lang="zh-CN">中文版</a></small></p>
      </section>
    </article>
    <aside class="sidebar"><h2>Related</h2><p>Answers on this page come from Zhengzhong Fulfillment's published service pages and rates. Actual scope is confirmed per project.</p><ul><li><a href="/en/services/fulfillment/">U.S. order fulfillment</a></li><li><a href="/en/services/inventory-transfer/">Inventory transfer &amp; relabeling</a></li><li><a href="/en/price/">Online estimate</a></li><li><a href="/en/about/">About Zhengzhong Fulfillment</a></li></ul></aside>
  </div>
</main>'''
