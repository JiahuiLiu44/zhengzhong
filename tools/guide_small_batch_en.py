"""English answer page: small-volume product testing with a U.S. warehouse."""
import html as h
from guide_small_batch import table

LANG = "en"
PATH = "/en/guides/small-batch-testing-us-warehouse/"
ZH_PATH = "/guides/small-batch-testing-us-warehouse/"
ALTERNATES = [("zh-CN", ZH_PATH), ("en", PATH), ("en-US", PATH), ("x-default", ZH_PATH)]
HEADER_REPLACE = [('href="/services/fulfillment/" lang="zh-CN"', f'href="{ZH_PATH}" lang="zh-CN"')]
TITLE = "Testing Products with a U.S. Fulfillment Warehouse: What a Few Orders a Day Cost | Zhengzhong Fulfillment"
H1 = "Testing products with a U.S. fulfillment warehouse: what a few orders a day cost"
SHORT = "Small-volume testing costs"
CARD = "How a few orders a day are billed"
LLMS_NOTE = "how 0–49 orders/day are billed, the volumetric weight rule and a worked example"
DESC = "How U.S. warehouse fulfillment is billed when you ship only a few to a few dozen orders a day: testing-tier handling fees, extra items, volumetric weight, receiving, free storage period and materials, with a 20-orders-a-day example at Zhengzhong Fulfillment rates."
UPDATED = "2026-12-08"
PUBLISHED = "2026-12-08"

TRIAL = [("0–1 kg", "$0.80"), ("1–2 kg", "$1.00"), ("2–5 kg", "$1.50"), ("5–10 kg", "$2.00"), ("10–15 kg", "$2.50"), ("15–22 kg", "$3.00")]

EXAMPLE = [
    ("Order handling", "20 orders × $0.80 (general goods, 0–1 kg)", "$16.00", "Per order"),
    ("Extra items", "4 orders with 1 extra item each: 4 × $0.30", "$1.20", "Per item, from the 2nd item"),
    ("Receiving", "6 cartons, 1 SKU per carton: 6 × $0", "$0.00", "Per carton, once on arrival"),
    ("Storage", "Inventory sells through within 30 days", "$0.00", "Per m³ per day; days 0–30 free"),
    ("Materials", "Seller's own packaging", "$0.00", "Per piece if warehouse boxes or mailers are used"),
]

FAQ = [
    ("Can I use a U.S. warehouse with only a few orders a day?", "Yes. At Zhengzhong Fulfillment, 0–49 orders/day is a separate testing tier: $0.80 per order for general goods at 0–1 kg. Any other conditions are confirmed by the team."),
    ("How much more is the testing tier than high-volume tiers?", "For general goods at 0–1 kg, 0–49 orders/day is $0.80 per order and 500+ orders/day is $0.65 per order, a difference of $0.15. Weight bands above 2 kg cost the same in every tier."),
    ("Does $0.80 per order include last-mile shipping?", "No. $0.80 is the in-warehouse order handling fee covering order processing, scan verification, packing and outbound scanning. Last-mile shipping, extra items, receiving, storage and materials are billed separately."),
    ("Which weight is used for light but bulky products?", "The greater of volumetric weight and actual weight. Volumetric weight = length × width × height (cm) ÷ 6000, or (inches) ÷ 167. The handling fee uses the packed parcel's total weight."),
    ("How long can test inventory sit without storage fees?", "Days 0–30 are free. Days 31–90 cost $0.60 per cubic meter per day, and the rate rises with inventory age. If a small test batch sells within 30 days, there is no storage fee."),
]


def render():
    faq = "".join(f"<details><summary>{h.escape(q)}</summary><p>{h.escape(a)}</p></details>" for q, a in FAQ)
    return f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span aria-hidden="true">/</span><a href="/en/services/fulfillment/">U.S. order fulfillment</a><span aria-hidden="true">/</span><span aria-current="page">{SHORT}</span></nav>
    <div class="eyebrow">Testing guide · Fulfillment</div>
    <h1>{H1}</h1>
    <p class="lead">You can use a U.S. fulfillment warehouse even with a few to a few dozen orders a day. At Zhengzhong Fulfillment, 0–49 orders/day is the testing tier: $0.80 per order for general goods at 0–1 kg. At 20 orders a day with inventory sold within 30 days, in-warehouse fees come to about $17 a day, excluding inbound freight and last-mile shipping. Each item is broken down below.</p>
    <div class="actions"><a class="button" href="#example">See the 20-orders-a-day example</a><a class="button secondary" href="/en/price/">Get an estimate</a></div>
  </div></div>
  <nav class="jump-links" aria-label="On this page"><div class="container"><a href="#rates">Testing-tier rates</a><a href="#weight">Which weight counts</a><a href="#example">Example</a><a href="#other">Separate charges</a><a href="#tips">Ways to save</a><a href="#faq">FAQ</a></div></nav>
  <div class="container content">
    <article>
      <section id="rates">
        <h2>Testing-tier rates: 0–49 orders a day</h2>
        <p>Order handling is priced by daily volume tier and parcel weight. The table shows general-goods rates in the testing tier, covering order processing, scan verification, packing and outbound scanning. Exactly 50 orders a day moves into the 50–99 tier.</p>
        {table("Testing-tier order handling, general goods · USD per order", ["Parcel weight", "0–49 orders/day"], TRIAL)}
        <p>Sensitive goods add $0.10 per order in the matching tier; acceptance is confirmed after you share product details.</p>
      </section>
      <section id="weight">
        <h2>Which weight counts: check volumetric weight</h2>
        <p>The handling fee uses the total weight of the packed parcel, including multi-SKU orders. For bulky items, the greater of volumetric weight and actual weight applies:</p>
        <ul><li>Volumetric weight = length × width × height (cm) ÷ 6000</li><li>or length × width × height (inches) ÷ 167</li></ul>
        <div class="note"><p>Example: a product weighs 0.6 kg and the packed parcel measures 30 × 20 × 15 cm. Volumetric weight is 9000 ÷ 6000 = 1.5 kg, so it bills in the 1–2 kg band ($1.00 per order in the testing tier), not the 0–1 kg band at $0.80. Measure your packaging before testing to avoid underestimating costs.</p></div>
      </section>
      <section id="example">
        <h2>Example: 20 orders a day, sold within 30 days</h2>
        <p>Assume general goods, parcels of 0–1 kg, 20 orders a day of which 4 contain 2 items; 6 inbound cartons with one SKU each; inventory sold within 30 days; seller's own packaging.</p>
        {table("In-warehouse cost example at 20 orders a day", ["Item", "Calculation", "Amount", "Billing unit"], EXAMPLE)}
        <p>Total: about $17.20 a day in in-warehouse fees, or about $0.86 per order. This excludes inbound freight, last-mile shipping and taxes; actual fees follow order data and system records.</p>
      </section>
      <section id="other">
        <h2>What is billed separately</h2>
        <ul>
          <li><strong>Extra items</strong>: $0.30 per item from the 2nd item in the same order.</li>
          <li><strong>Receiving</strong>: per carton; 1 SKU per carton $0, 2–5 SKUs $1 per carton, more than 5 SKUs $2 per carton.</li>
          <li><strong>Storage</strong>: days 0–30 free; 31–90 days $0.60, 91–120 days $0.80, 121–180 days $1.00, 181–365 days $1.50, over 365 days $2.00 per cubic meter per day.</li>
          <li><strong>Materials</strong>: bubble mailer $0.50, 30×40 poly mailer $0.50, small carton $3 each.</li>
          <li><strong>Last-mile shipping</strong>: quoted separately by channel, destination and parcel data.</li>
        </ul>
      </section>
      <section id="tips">
        <h2>Ways to save while testing</h2>
        <ol class="steps">
          <li><strong>Send small batches</strong>Ship what you can sell within 30 days to avoid storage fees.</li>
          <li><strong>One SKU per carton</strong>Single-SKU cartons have no receiving fee; 2–5 SKUs cost $1 per carton.</li>
          <li><strong>Measure packaging first</strong>Volumetric weight can push orders into a higher weight band.</li>
          <li><strong>Supply suitable packaging</strong>If products don't need repacking, you avoid material charges.</li>
          <li><strong>Let tiers drop as you grow</strong>At 50, 100 and 500 orders a day, 0–2 kg rates drop automatically.</li>
        </ol>
      </section>
      <section id="faq" class="faq">
        <h2>Frequently asked questions</h2>
        {faq}
      </section>
      <section id="next">
        <h2>Next step</h2>
        <p>For what else to check when choosing a warehouse, see <a href="/en/guides/how-to-choose-us-warehouse/">How to choose a U.S. fulfillment warehouse</a>. To estimate with your own weights and volumes, use the <a href="/en/price/">online estimate</a> or contact <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a> (WeChat: zhengzhonghwc).</p>
        <p><small>Updated {UPDATED} · Reviewed by the Zhengzhong Fulfillment operations team (Henan Zhengzhong Technology Co., Ltd.). Prices are in-warehouse unit rates in USD, checked 2026-11-06; final fees are confirmed by the team. <a href="{ZH_PATH}" lang="zh-CN">中文版</a></small></p>
      </section>
    </article>
    <aside class="sidebar"><h2>Related</h2><p>Figures on this page come from Zhengzhong Fulfillment's published rates and estimator rules. Actual scope is confirmed per project.</p><ul><li><a href="/en/services/fulfillment/">U.S. order fulfillment</a></li><li><a href="/en/guides/how-to-choose-us-warehouse/">How to choose a U.S. warehouse</a></li><li><a href="/en/price/">Online estimate</a></li><li><a href="/en/about/">About Zhengzhong Fulfillment</a></li></ul></aside>
  </div>
</main>'''
