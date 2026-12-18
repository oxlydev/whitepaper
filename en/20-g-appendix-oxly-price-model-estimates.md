# G Appendix: OXLY Price Model Estimates

{% hint style="warning" %}
**Estimates, not guarantees.** This appendix estimates how adoption, trading volume, staking, and new buyer inflows could affect the OXLY price, starting from the $0.025 planning reference price. All figures are **estimates** that depend entirely on the assumptions below. The actual price is set by the market and may be far lower or higher, including below the reference price. These estimates are not predictions, targets, promises of return, or a solicitation to buy. Read Section 17 (Risk Factors & Legal Disclaimer).
{% endhint %}

## G-1. Estimation Formula

| | Name | Formula |
|---|---|---|
| **P** | ****Next-Month Price****<br>*ε = 0.5 · change −40%…+60%/month* | P<sub>t+1</sub> = P<sub>t</sub> × [1 + ε × (Demand − Sales) ÷ (Free Float)] |
| **D** | ****Demand (OXLY)****<br>*bought from the market* | Buyback + New Buyers + Listings & Launchpads + New Stake |
| **S** | ****Sales (OXLY)****<br>*supply sold to the market* | Airdrop × % Sold + Operational + Gas Subsidy + 30% Contributors + 50% Foundation + 30% Staking Rewards + 50% of Listing & Launchpad Fees (operational share) |

*Reference price $0.025 (not a set price: the project does not sell OXLY). All demand and sales components are calculated in OXLY per month.*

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
| Listings · launchpads per month | 2 · 1 | 5 · 2 | 15 · 5 |
| Gas Subsidy per month | 50K | 150K | 300K |
| Airdrop claimed · sold immediately | 70% · 60% | 80% · 45% | 90% · 30% |
| Average fee discount | 10% | 15% | 20% |

## G-4. Estimated Results

<figure><img src=".gitbook/assets/en-figure-21.svg" alt="Estimated OXLY price by scenario, starting from the $0.025 reference price (logarithmic scale)."><figcaption><p>Estimated OXLY price by scenario, starting from the $0.025 reference price (logarithmic scale).</p></figcaption></figure>

<figure><img src=".gitbook/assets/en-figure-22.svg" alt="Estimated circulating market cap by scenario (logarithmic scale)."><figcaption><p>Estimated circulating market cap by scenario (logarithmic scale).</p></figcaption></figure>

| Scenario | Month | Est. price | Circulating | Free float | Daily volume | Est. market cap | Mcap per $1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Low | 6 | $0.0219 | 7.0M | 5.3M | $0.15M | $0.15M | $0.66 |
| Low | 12 | $0.0252 | 18.4M | 14.2M | $0.27M | $0.46M | $0.65 |
| Low | 24 | $0.0338 | 38.6M | 29.7M | $0.50M | $1.3M | $0.65 |
| Base | 6 | $0.0927 | 8.5M | 3.9M | $0.81M | $0.78M | $1.09 |
| Base | 12 | $0.1865 | 22.0M | 11.1M | $1.54M | $4.1M | $0.99 |
| Base | 24 | $0.3412 | 46.1M | 23.4M | $3.00M | $15.8M | $0.98 |
| High | 6 | $0.2621 | 10.2M | 2.1M | $2.57M | $2.7M | $2.47 |
| High | 12 | $1.0591 | 26.0M | 6.8M | $5.04M | $27.6M | $1.91 |
| High | 24 | $2.6609 | 54.7M | 14.2M | $10.00M | $145.5M | $1.93 |

* **Low:** the price dips to ±$0.0187 as session 1 airdrop selling outweighs demand, then recovers slowly. Volume and adoption are the key requirements.
* **Base:** ±13.6× the reference price over 24 months, with a market cap of ±$15.8M at $3M of daily volume.
* **High:** rises sharply because staking and Gas Staking hold most of the supply (free float of ±26%).

## G-5. Limitations of the Estimates

1. The elasticity ε is an assumption: ε = 0.25 roughly halves the increase, and ε = 1.0 roughly doubles it.
2. The share of the airdrop sold immediately strongly determines the price direction in the first 6 months.
3. General crypto market conditions (bear markets) are not modeled.
4. The High scenario depends on Tier 5 market makers and thousands of stakers.
5. Airdrop sessions 2 and 3 are assumed every 6 months at their maximum quota; if they come later or their quota is smaller (higher price), supply is smaller.
