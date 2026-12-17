# G Appendix: OXLY Price Model Estimates

{% hint style="warning" %}
**Estimates, not guarantees.** This appendix estimates how adoption, trading volume, staking, and new buyer inflows could affect the OXLY price, starting from an initial price of $0.01. All figures are **estimates** that depend entirely on the assumptions below. The actual price is set by the market and may be far lower or higher, including below the initial price. These estimates are not predictions, targets, promises of return, or a solicitation to buy. Read Section 17 (Risk Factors & Legal Disclaimer).
{% endhint %}

## G-1. Estimation Formula

| | Name | Formula |
|---|---|---|
| **P** | ****Next-Month Price****<br>*ε = 0.5 · change −40%…+60%/month* | P<sub>t+1</sub> = P<sub>t</sub> × [1 + ε × (Demand − Sales) ÷ (Free Float)] |
| **D** | ****Demand (OXLY)****<br>*bought from the market* | Buyback + New Buyers + Listings + New Stake |
| **S** | ****Sales (OXLY)****<br>*supply sold to the market* | Airdrop × % Sold + Operational + Gas Subsidy + 30% Contributors + 50% Foundation + 30% Staking Rewards |

*Initial price $0.01. All demand and sales components are calculated in OXLY per month.*

## G-2. New Buyers and Market Cap

A buyer who spends **I dollars** buys I ÷ P OXLY. From the formula above:

| | Name | Formula |
|---|---|---|
| **ΔP** | ****Price Increase****<br>*Price Impact* | ΔP ÷ P = ε × I ÷ (P × Free Float) |
| **ΔMC** | ****Market Cap Increase****<br>*Market Cap Impact* | ΔMcap = ε × I × Circulating ÷ (Free Float) |

| Condition | Circulating ÷ Free Float | Estimated market cap added per $1 of buying |
|---|---:|---:|
| 80% freely circulating | 1.25 | $0.63 |
| 50% freely circulating | 2.0 | $1.00 |
| 25% freely circulating | 4.0 | $2.00 |
| 10% freely circulating | 10.0 | $5.00 |

The more OXLY is held in staking, Gas Staking, and listings, the smaller the free float and the larger the impact of each dollar of buying. The reverse also holds: each dollar of selling reduces market cap by the same multiplier.

## G-3. Scenario Assumptions (Values at Month 24)

| Assumption | Low | Base | High |
|---|---:|---:|---:|
| Daily spot volume | $50k → $500k | $200k → $3M | $500k → $10M |
| New buyers per month · average purchase | 50 → 500 · $100 | 200 → 3,000 · $200 | 500 → 10,000 · $300 |
| Gas Staking (Tier 1/2/3/4/5) | 300/50/10/2/0 | 1,000/200/40/10/1 | 2,000/400/60/15/2 |
| Share of circulating supply in Oxly Staking | 15% | 25% | 30% |
| Listings per month | 2 | 5 | 15 |
| Airdrop claimed · sold immediately | 70% · 60% | 80% · 45% | 90% · 30% |
| Average fee discount | 10% | 15% | 20% |

## G-4. Estimated Results

<figure><img src=".gitbook/assets/en-figure-21.svg" alt="Estimated OXLY price by scenario, starting from the $0.01 initial price (logarithmic scale)."><figcaption><p>Estimated OXLY price by scenario, starting from the $0.01 initial price (logarithmic scale).</p></figcaption></figure>

<figure><img src=".gitbook/assets/en-figure-22.svg" alt="Estimated circulating market cap by scenario (logarithmic scale)."><figcaption><p>Estimated circulating market cap by scenario (logarithmic scale).</p></figcaption></figure>

| Scenario | Month | Est. price | Circulating | Free float | Daily volume | Est. market cap | Mcap per $1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Low | 6 | $0.0080 | 31.3M | 24.0M | $0.15M | $0.3M | $0.65 |
| Low | 12 | $0.0086 | 71.8M | 55.5M | $0.27M | $0.6M | $0.65 |
| Low | 24 | $0.0110 | 140.9M | 108.2M | $0.50M | $1.5M | $0.65 |
| Base | 6 | $0.0730 | 35.2M | 14.6M | $0.81M | $2.6M | $1.20 |
| Base | 12 | $0.1151 | 84.0M | 37.4M | $1.54M | $9.7M | $1.12 |
| Base | 24 | $0.1809 | 176.6M | 79.3M | $3.00M | $32.0M | $1.11 |
| High | 6 | $0.1049 | 37.9M | 4.1M | $2.57M | $4.0M | $4.68 |
| High | 12 | $0.9012 | 91.8M | 16.5M | $5.04M | $82.7M | $2.77 |
| High | 24 | $2.7805 | 199.5M | 40.5M | $10.00M | $554.8M | $2.46 |

* **Low:** the price dips to ±$0.0077 as airdrop selling outweighs demand, then recovers slowly. Volume and adoption are the key requirements.
* **Base:** ±18× the initial price over 24 months, with a market cap of ±$32M at $3M of daily volume.
* **High:** rises sharply because staking holds most of the supply (free float of 15–20%).

## G-5. Limitations of the Estimates

1. The elasticity ε is an assumption: ε = 0.25 roughly halves the increase, and ε = 1.0 roughly doubles it.
2. The share of the airdrop sold immediately strongly determines the price direction in the first 6 months.
3. General crypto market conditions (bear markets) are not modeled.
4. The High scenario depends on Tier 5 market makers and thousands of stakers.
5. Airdrop sessions 2–4 are assumed every 6 months; if they come later, supply is smaller.
