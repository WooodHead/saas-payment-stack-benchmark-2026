# SaaS & AI Payment Stack Benchmark (2026)

Verified **December 2026** adoption dataset (CSV) from **31,652** confirmed commercial products (`31,293` software products, `30,279` new-cohort products) paired with official 2026 fee schedules and a zero-dependency Python fee calculator comparing **Stripe** and major **Merchant of Record (MoR)** platforms.

- **Interactive web fee calculator (Stripe vs MoR):** https://audit.windtask.com/payment-fees
- **Interactive Lemon Squeezy 2027 shutdown & migration calculator:** https://audit.windtask.com/lemon-squeezy-migration
- **Top 50 SaaS launch directories interactive filter:** https://audit.windtask.com/directories
- **2026 SaaS pricing benchmark & $20 custom competitor pack:** https://audit.windtask.com/pricing-data
- **500 paid micro-SaaS pricing dataset ($9 instant CSV/JSON):** https://audit.windtask.com/?utm_source=github&utm_medium=readme&utm_campaign=saas_payment_stack_benchmark_2026
- **Free LLM API credits & low-cost VPS comparison:** https://credits.windsail.link/

## Detected Payment Provider Adoption (December 2026)

Counts come from verified public checkout and pricing signals across confirmed commercial products (a product may expose multiple payment options).

| Provider | All Products | Software Products | New Cohort | 2026 Note |
| :--- | ---: | ---: | ---: | :--- |
| Stripe | 1,645 | 1,624 | 1,590 | Standard processor; separate tax/MoR add-ons |
| Paddle | 184 | 184 | 177 | Established MoR for B2B SaaS |
| Polar | 128 | 128 | 128 | Developer MoR (new-cohort favorite) |
| PayPal | 105 | 103 | 96 | Wallet / secondary checkout option |
| Lemon Squeezy | 97 | 96 | 95 | **Closed to new sign-ups Nov 16, 2026; shuts down Mar 31, 2027** |
| Gumroad | 78 | 78 | 77 | Creator MoR |
| Dodo Payments | 48 | 48 | 48 | MoR for indie SaaS & AI tools |
| Razorpay | 29 | 28 | 26 | India-focused processor |
| Chargebee | 23 | 20 | 17 | Billing layer on top of processors |
| Creem | 23 | 23 | 23 | Flat-rate MoR (`3.9% + $0.40`) |
| FastSpring | 18 | 18 | 17 | Enterprise / desktop software MoR |

## 2026 Fee Schedule Snapshot (USD)

| Provider | Type | Monthly Fee | Base Rate | Non-US Card | Subscription | Status |
| :--- | :--- | ---: | :--- | ---: | ---: | :--- |
| [Stripe (Standard US)](https://stripe.com/pricing) | Processor | `$0` | `2.9% + $0.30` | `+1.5%` | `0%` | Active |
| [Creem](https://www.creem.io/pricing) | MoR | `$0` | `3.9% + $0.40` | `0%` | `0%` | Active |
| [Dodo Payments](https://dodopayments.com/pricing) | MoR | `$0` | `4.0% + $0.40` | `+1.5%` | `+0.5%` | Active |
| [Polar (Starter)](https://polar.sh/pricing) | MoR | `$0` | `5.0% + $0.50` | `+1.5%` | `0%` | Active |
| [Polar (Pro)](https://polar.sh/pricing) | MoR | `$20` | `3.8% + $0.40` | `+1.5%` | `0%` | Active |
| [Paddle](https://www.paddle.com/pricing) | MoR | `$0` | `5.0% + $0.50` | `0%` | `0%` | Active |
| [Gumroad (Direct)](https://gumroad.com/pricing) | MoR | `$0` | `10% + $0.50` + processing (~`12.9% + $0.80`) | `0%` | `0%` | Active |
| [Lemon Squeezy](https://www.lemonsqueezy.com/pricing) | MoR | `$0` | `5.0% + $0.50` | `+1.5%` | `+0.5%` | Sunsetting |

*Always verify payout, refund, dispute, and FX conversion fees directly on each vendor's official pricing page before switching billing providers.*

## Quick CLI Usage (Python 3, Zero Dependencies)

```bash
# Default: $29 x 100 orders/mo, 50% international cards, one-time
python3 scripts/compare_fees.py

# Recurring SaaS subscription at $49/mo x 60 customers, 70% international
python3 scripts/compare_fees.py --price 49 --orders 60 --intl-share 0.7 --recurring

# Include sunsetting Lemon Squeezy for migration comparison
python3 scripts/compare_fees.py --price 29 --orders 100 --include-sunset
```

## Companion SaaS Stack Calculators & Partner Benchmarks (2026)

> **Disclosure:** Some links below contain affiliate/partner links via `scrapemath.windseed.app`, `affledger.windseed.app`, and `windseed.app`. If you sign up or subscribe through them, we may earn a referral fee or commission at no extra cost to you.

- **Virtual Data Room Calculator (Papermark — 20% off 3 mo vs FuseBase vs Notion):** [scrapemath.windseed.app/dataroom-math](https://scrapemath.windseed.app/dataroom-math)
- **Client Portal Cost Calculator (FuseBase vs Notion vs Softr):** [scrapemath.windseed.app/portal-math](https://scrapemath.windseed.app/portal-math)
- **Form Builder Cost Calculator (MakeForms vs Typeform vs Jotform):** [scrapemath.windseed.app/form-math](https://scrapemath.windseed.app/form-math)
- **SaaS Affiliate Directory (157 programs, 61 comparisons):** [affledger.windseed.app](https://affledger.windseed.app)

## License

MIT — see `LICENSE`.

*Tip: Migrating off Lemon Squeezy before March 31, 2027? Use the interactive [Lemon Squeezy Migration Savings Calculator](https://audit.windtask.com/lemon-squeezy-migration), explore 31,000+ product percentiles at [TeardownDesk Pricing Data](https://audit.windtask.com/pricing-data), or download the [500 paid micro-SaaS dataset ($9)](https://windseed.app/niche-database?from=saas-payment-benchmark).*

## Live Data APIs & Remote MCP

- **MarketScope Remote MCP (2 free calls/day, no key)**: `claude mcp add --transport http marketscope https://marketscope.windseed.app/mcp` — query 31.6k commercial SaaS pricing pages, 475k+ digital products (52 stores) & app stores ([docs & $19 credit pack / $19/mo](https://marketscope.windseed.app/#pricing))
- **Remote MCP (free, no key)**: `https://mcp.windtask.com/mcp` ([docs](https://mcp.windtask.com/))
- **Bulk Pay-Per-Event API (Apify Store)**: [SaaS Pricing & Traffic Database (31k+ Tools, $4/1K)](https://apify.com/windseed/saas-pricing-traffic-intelligence) · [Digital Products Marketplace Intel ($2/1K)](https://apify.com/windseed/digital-products-marketplace-intel)
- **Instant Audit Pack (Dodo Payments)**: [Free SPF/DKIM/DMARC Check + 165-Check SEO & Email Audit Pack ($29)](https://audit.windtask.com/email-deliverability)

> **Partner Disclosure:** Links below use tracked referral redirects on `windseed.app/go/`. We may earn a commission if you upgrade, at no extra cost to you.

- [Cal.com — 20% off first year](https://windseed.app/go/cal?from=saas-payment-benchmark&surface=github&placement=readme) — book custom enterprise pricing calls and onboarding walkthroughs.
- [Mailcoach — Pay per email sent](https://windseed.app/go/mailcoach?from=saas-payment-benchmark&surface=github&placement=readme) — send payment receipts, renewal reminders, and billing notices via AWS SES or hosted delivery.
- [Flare — 10-day free trial](https://windseed.app/go/flare?from=saas-payment-benchmark&surface=github&placement=readme) — catch payment webhook failures and checkout errors in real time.
