# 12 Value Accrual & Token Growth Potential

{% hint style="warning" %}
**Illustrative only.** This section explains the mechanisms that link platform activity to OXLY demand and supply using a simple model and hypothetical inputs. These figures are not predictions, price targets, or promises. The OXLY price is set by buyers and sellers and can go down as well as up.
{% endhint %}

## 12.1 The Value Cycle

<figure><img src=".gitbook/assets/en-figure-11.svg" alt="figure"><figcaption><p></p></figcaption></figure>

OXLY accrues value through two fundamental mechanisms working simultaneously: organic **demand** growth in line with platform adoption and trading volume, and controlled **supply** that is issued only as distribution is realized (on-demand mint) and is permanently reduced through burns.

## 12.2 Demand Drivers

| Demand Driver | Mechanism | Demand Characteristics |
|---|---|---|
| **Buyback Program** | 80% of spot trading fees across all three networks is allocated to buying OXLY directly on the open market. | Recurring; grows with trading volume. |
| **Token Listing** | Every project submission must pay a fee of 50,000 OXLY (50% burned). | Recurring; rises as more new projects join. |
| **Launchpad** | Every project launching a token on the Oxly launchpad pays 50,000 OXLY (50% burned), for any chain. | Recurring; rises with the number of launches. |
| **Trading Fee Discounts** | Staking up to 1,500,000 OXLY for spot fee discounts of up to 100%. | Held/staked; rises with the scale of trader and market maker activity. |
| **Gas-Free Trading** | Active traders stake OXLY to obtain OXG capacity. | Held/staked; grows with order placement frequency. |
| **Staking Rewards** | Staking with yields of up to 24% APY and no lock-up. | Held/staked; voluntarily reduces circulating liquidity. |
| **Gas Shortfall Compensation** | OXG shortfalls are paid in OXLY, which is then burned permanently. | Recurring; directly reduces circulating supply. |

## 12.3 Limited Circulating Supply, Multiple Utilities

### Origin of the Initial Circulating Supply

No insider starts the launch holding a large allocation, and the project never sells OXLY. Throughout the first six months after TGE, almost all OXLY in circulation comes from session 1 airdrop claims—and is minted only when participants claim it.

| Scheduled source, months 0–6 | Max. OXLY | Share |
|---|---:|---:|
| Airdrop (session 1), earned by the community | 8,000,000 | 88.9% |
| Operational Cost | 1,000,000 | 11.1% |
| Core Contributors (12-month cliff) | 0 | 0% |
| Foundation (6-month cliff) | 0 | 0% |
| **Total** | **9,000,000** | **100%** |

### Utility Demand vs. Scheduled Supply Simulation (First 6 Months)

| Utility Category | Adoption Scenario Assumption | Requirement |
|---|---|---:|
| Oxly Gas Staking | 1,000 Tier 1 traders, 200 Tier 2, 40 Tier 3, 10 Tier 4, and 1 Tier 5 market maker | 7,400,000 OXLY |
| Oxly Staking | Community participation in yield staking | 1,000,000 OXLY |
| Token Listing Fees | 5 listings per month for 6 months (30 × 50,000 OXLY) | 1,500,000 OXLY |
| Launchpad Fees | 10 launches in 6 months (10 × 50,000 OXLY) | 500,000 OXLY |
| **Total Platform Utility Demand** | **Cumulative utility demand over the first 6 months** | **10,400,000 OXLY** |
| **Maximum Scheduled Supply** | Maximum emission over the same period | **9,000,000 OXLY** |

<figure><img src=".gitbook/assets/en-figure-12.svg" alt="Platform utility demand versus maximum scheduled supply, months 0–6 (millions of OXLY, example scenario)"><figcaption><p>Platform utility demand versus maximum scheduled supply, months 0–6 (millions of OXLY, example scenario)</p></figcaption></figure>

In this moderate adoption scenario, the platform's own utility demand exceeds the maximum scheduled supply of the first six months by **1,400,000 OXLY**—before accounting for buybacks or holders who keep their tokens. Because all minting quotas are locked in the token contract, the protocol cannot add supply in response to demand; balancing happens entirely through the price on the open market (price discovery).

## 12.4 Buyback Model

| | Name | Formula |
|---|---|---|
| **BB** | ****Annual Buyback (USD)**** | BB = Daily Spot Volume × 365 × 0.2% × 80% = Daily Spot Volume × 0.584 |

*Where: 365 = days per year · 0.2% = 0.1% maker fee + 0.1% taker fee per trade · 80% = share of fees allocated to buyback & burn.*

<figure><img src=".gitbook/assets/en-figure-13.svg" alt="Annual buyback & burn by daily spot volume (USD millions, gross)"><figcaption><p>Annual buyback & burn by daily spot volume (USD millions, gross)</p></figcaption></figure>

| Share of current 3-chain DEX spot volume | Daily volume | Annual buyback |
|---|---:|---:|
| 0.1% | ~$5.3M | ~$3.1M |
| 0.5% | ~$26.3M | ~$15.4M |
| 1.0% | ~$52.6M | ~$30.7M |
| 2.0% | ~$105.2M | ~$61.4M |

*DEX spot volume across the three chains was ±$158 billion in September 2026 (±$5.3 billion per day, Section 3.3). Staker fee discounts reduce the buyback proportionally.*

## 12.5 Buyback Yield (Buyback to Market Cap Ratio)

| | Name | Formula |
|---|---|---|
| **BY** | ****Buyback Yield****<br>*Buyback to Market Cap Ratio* | Buyback Yield = (Annual Buyback Value) ÷ (Circulating Market Cap) |

The analysis in this section uses a conservative assumption of 25,000,000 OXLY in circulation—more than twice the scheduled supply at the end of Year 1 (11,500,000 OXLY).

| Price | Market cap (25M) | Yield @ $0.1M/day | @ $1M/day | @ $5M/day |
|---:|---:|---:|---:|---:|
| $0.01 | $0.25M | 23.4% | 234% | 1,168% |
| $0.025 | $0.63M | 9.3% | 93.4% | 467% |
| $0.05 | $1.25M | 4.7% | 46.7% | 234% |
| $0.10 | $2.50M | 2.3% | 23.4% | 117% |
| $0.25 | $6.25M | 0.9% | 9.3% | 46.7% |

A buyback yield above 100% means that within one year, the protocol's buyback funds would have to absorb more OXLY than the entire circulating supply at that price—a condition that is mathematically impossible without market price appreciation. The buyback mechanism therefore creates **upward price pressure that builds progressively as trading volume grows**, until the yield reaches equilibrium with sell-side liquidity in the market.

## 12.6 Emission Break-Even Threshold

| | Name | Formula |
|---|---|---|
| **BEV** | ****Break-Even Daily Volume**** | BEV = (Annual Scheduled Emission × OXLY Price) ÷ 0.584 |

| Price | Year 1 (11.5M) | Years 2–4 (6.5M/year) | Airdrop session 2 (max. 12M) | Airdrop session 3 (max. 17M) |
|---:|---:|---:|---:|---:|
| $0.01 | $0.20M/day | $0.11M/day | + $0.21M/day | + $0.29M/day |
| $0.025 | $0.49M/day | $0.28M/day | + $0.51M/day | + $0.73M/day |
| $0.05 | $0.98M/day | $0.56M/day | + $1.03M/day | + $1.46M/day |
| $0.10 | $1.97M/day | $1.11M/day | + $2.05M/day | + $2.91M/day |

Above the break-even volume, the buying generated by the protocol buyback exceeds the value of all scheduled emissions entering circulation—even in the extreme scenario where 100% of newly released tokens are sold immediately. After Year 5, every vesting schedule is complete and scheduled emission drops to zero, so the same trading volume delivers a far stronger net deflationary effect.

## 12.7 Price-Inelastic Product Demand

| Product activity (example) | OXLY bought from the market / year | OXLY burned / year |
|---|---:|---:|
| 10 listings per month | 6,000,000 | 3,000,000 |
| 25 listings per month | 15,000,000 | 7,500,000 |
| 5 launchpad launches per month | 3,000,000 | 1,500,000 |
| 10 market makers in Tier 5 | 15,000,000 staked | — |

This demand operates outside the fee-based buyback and is independent of OXLY market price fluctuations. Because the listing and launchpad fees (50,000 OXLY) are fixed in OXLY units, every project must absorb a constant number of tokens from the open market regardless of the token's price at the time.

## 12.8 24-Month Token Flow Simulation

Oxly models net token flow over the first 24 months under three adoption scenarios, comparing every source of new supply—the airdrop (sessions 2 and 3 assumed every six months at their maximum quota), vesting, staking rewards and the Gas Subsidy—against the OXLY locked in staking contracts and burned from listing and launchpad fees. The model is built in real token units, so its results are objective and do not depend on any price assumptions.

| Assumptions at month 24 | Low | Base | High |
|---|---:|---:|---:|
| Daily spot volume | $0.5M | $3M | $10M |
| Gas Staking users (Tier 1/2/3/4/5) | 300/50/10/2/0 | 1,000/200/40/10/1 | 2,000/400/60/15/2 |
| Share of circulating OXLY in Oxly Staking | 15% | 25% | 30% |
| Listings · launchpads per month | 2 · 1 | 5 · 2 | 15 · 5 |
| Gas Subsidy per month | 50K | 150K | 300K |

<figure><img src=".gitbook/assets/en-figure-14.svg" alt="Where released OXLY flows, Base scenario, before buyback & burn (millions of OXLY). The three layers add up to total OXLY released; the operational half of listing and launchpad fees is counted back into the free float."><figcaption><p>Where released OXLY flows, Base scenario, before buyback & burn (millions of OXLY). The three layers add up to total OXLY released; the operational half of listing and launchpad fees is counted back into the free float.</p></figcaption></figure>

<figure><img src=".gitbook/assets/en-figure-15.svg" alt="Share of released OXLY that is freely tradable (free float), before buyback & burn. The lower it is, the more OXLY is held in staking and utility."><figcaption><p>Share of released OXLY that is freely tradable (free float), before buyback & burn. The lower it is, the more OXLY is held in staking and utility.</p></figcaption></figure>

<figure><img src=".gitbook/assets/en-figure-16.svg" alt="Cumulative USD from the 80% of spot trading fees allocated to buyback & burn, after staker fee discounts."><figcaption><p>Cumulative USD from the 80% of spot trading fees allocated to buyback & burn, after staker fee discounts.</p></figcaption></figure>

| Scenario | Month | OXLY released | Held in staking | Free float | Cumulative buyback USD |
|---|---:|---:|---:|---:|---:|
| Low | 12 | 18.4M | 3.5M | 77% | $0.08M |
| Low | 24 | 38.6M | 7.3M | 77% | $0.29M |
| Base | 12 | 22.0M | 9.2M | 51% | $0.43M |
| Base | 24 | 46.1M | 18.9M | 51% | $1.57M |
| High | 12 | 26.0M | 14.5M | 26% | $1.28M |
| High | 24 | 54.7M | 29.8M | 26% | $4.84M |

### Key Implications of the Simulation

The model shows the direct effect of utility lock-up on secondary market liquidity: in the Base scenario, about 40% of all released OXLY is locked in staking contracts and more is burned from listing and launchpad fees, leaving around half freely circulating—even before supply reduction from buybacks. In the High scenario, the free float shrinks to about 26% of total release. A structurally thinner free float increases market sensitivity, so every capital inflow or outflow produces larger price moves in either direction.
