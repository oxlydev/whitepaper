# 9 Tokenomics

## 9.1 Allocation

<figure><img src=".gitbook/assets/en-figure-07.svg" alt="Allocation of the 100,000,000 OXLY maximum supply: community 72%, team 28%"><figcaption><p>Allocation of the 100,000,000 OXLY maximum supply: community 72%, team 28%</p></figcaption></figure>

| Allocation | Share | OXLY | Group |
|---|---:|---:|---|
| Airdrop Program | 37% | 37M | Community |
| Staking Reward | 20% | 20M | Community |
| Gas Subsidy | 15% | 15M | Community |
| Core Contributors | 12% | 12M | Team |
| Operational Cost | 10% | 10M | Team |
| Foundation | 6% | 6M | Team |
| **Total** | **100%** | **100M** | **Community 72% · Team 28%** |

Each allocation has its own quota and minter in the token contract. There is no liquidity allocation, presale or reserve the project could sell: the first OXLY in circulation comes entirely from community airdrop claims.

| Allocation | Purpose | Release mechanism |
|---|---|---|
| Airdrop Program | Distribution to the community in 3 sessions (Chapter 13) | Minted when participants claim |
| Staking Reward | Oxly Staking rewards (Chapter 10) | Minted when rewards are claimed, max. 4M per year |
| Gas Subsidy | Gas relay so trading with OXG is gas-free on BNB Smart Chain (Chapter 6) | Minted as used, max. 360K per 30 days |
| Core Contributors | The core team building Oxly | 12-month cliff, then 16 quarterly tranches |
| Operational Cost | Monthly running costs of the maintenance team and servers | Linear per second over 5 years from TGE |
| Foundation | Audits & bug bounty, legal, marketing & partnerships; reported publicly every quarter | 6-month cliff, then linear over 48 months |

## 9.2 Minting Governance

At deployment, the circulating supply of OXLY is zero. The token contract stores a quota and a mint counter (`minted`) for each allocation; any mint request reverts when `minted + amount > quota`.

* **Registered Minters Only:** Only registered minters can mint, each only from its own allocation.
* **Permanently Locked Scheduled Allocations:** The minters of Core Contributors, Operational Cost, Foundation (vesting contract) and Airdrop Program (`OxlyAirdrop` contract) are locked permanently and cannot be changed by anyone, including the owner.
* **Multisig Control of Dynamic Allocations:** The Staking Reward and Gas Subsidy minters are managed by the owner multisig, but remain strictly bound by their quotas.
* **Permanently Deflationary:** Burned OXLY is removed permanently and never returns to any quota. The effective maximum supply can only go down, never up.

## 9.3 Vesting Schedule

All times are counted from TGE (month 0): the start of airdrop session 1, when the OXLY market, Oxly Staking and Gas Staking open. The TGE date is set once by the owner in the contract and announced in advance.

| Allocation | Recipient | Cliff | Pattern | Ends |
|---|---|---|---|---|
| Core Contributors | Team multisig | 12 months | 16 tranches × 750K OXLY every 3 months (months 12–57) | Month 57 |
| Foundation | Foundation multisig | 6 months | Linear per second over 48 months (125K OXLY/month) | Month 54 |
| Operational Cost | Operations wallet | — | Linear per second over 60 months (±167K OXLY/month) | Month 60 |
| Airdrop Program | Eligible participants | — | 3 sessions; full claim without vesting, or Claim & Stake | When session 3 ends |

All unlock schedules and team wallet addresses are shown on a public page of the platform, so anyone can check them.

## 9.4 Scheduled Annual Emission

<figure><img src=".gitbook/assets/en-figure-08.svg" alt="Maximum emission of the scheduled allocations (million OXLY). Airdrop sessions 2 and 3 (max. 29M) are not scheduled; each adds at most its quota when announced and run."><figcaption><p>Maximum emission of the scheduled allocations (million OXLY). Airdrop sessions 2 and 3 (max. 29M) are not scheduled; each adds at most its quota when announced and run.</p></figcaption></figure>

| Claim-based flows (additional) | Upper limit |
|---|---|
| Staking rewards | ≤ 4M per year, in full only when total stake > 16.7M |
| Gas Subsidy | ≤ 360K per 30 days (±4.4M per year) |
| Airdrop sessions 2 and 3 | Max. 12M and 17M, when the session is announced and run |

Unclaimed airdrop rewards and unused staking emission are **never minted**. Actual net emission is therefore always equal to or below the limits above, and is reduced further by burns.

## 9.5 Circulating Supply Schedule

| Timeline | Event and projected circulating supply |
|---|---|
| **TGE (month 0)** | Airdrop session 1 (X tasks) starts and the OXLY market opens. Circulating supply is 0 and grows as people claim (max. 8M). Operational Cost linear release starts (±5,500 OXLY per day). |
| **Month 2** | Session 1 ends (earlier if the 8M quota fills up). |
| **Month 5** | Session 1 claim window ends; ≈ 8.8M OXLY in circulation. |
| **Month 6** | Foundation linear release starts. |
| **Month 12** | First Core Contributors tranche. |
| **Not decided yet** | Airdrop session 2 (max. 12M) and session 3 (max. 17M), after which the airdrop program ends. |
| **Months 54 · 57 · 60** | Foundation (6M), Core Contributors (12M) and Operational Cost (10M) complete. |

## 9.6 Fair Launch and Price Discovery

OXLY launches without a presale, without pre-minted liquidity, and without a price set or defended by the team. The project never sells OXLY and does not provide USDT. The first OXLY in circulation comes from community airdrop claims, and the buy side comes from users who need OXLY for Gas Staking, staking, listing and the launchpad. The price forms entirely from trades between users on the Oxly order book.

For planning, this whitepaper uses a **reference price of $0.025**: at that price, an average airdrop of 200 OXLY is worth about $5, the threshold at which recipients start selling. This is only a planning assumption, not a set price.
