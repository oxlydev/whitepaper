# 13 Airdrop Program (Fairlaunch)

## 13.1 Overview

**37,000,000 OXLY** (37% of supply) is distributed to the community across **3 sessions**, each with a maximum quota enforced by the `OxlyAirdrop` contract. The airdrop is the only source of OXLY in circulation at TGE, and it is kept short so the market is not continuously flooded with free tokens.

<figure><img src=".gitbook/assets/en-figure-17.svg" alt="Airdrop quota per session, 37 million OXLY in total"><figcaption><p>Airdrop quota per session, 37 million OXLY in total</p></figcaption></figure>

| Session | Focus | Timing | Expected participants | Max. quota | Share of supply |
|---|---|---|---:|---:|---:|
| 1 | Community: tasks on X (Twitter) | 2 months before TGE; claims open at TGE | 40,000 | 8M | 8% |
| 2 | Product: using a new Oxly feature, e.g. Perpetual | Announced in advance | ±50,000 | 12M | 12% |
| 3 | The next product | Announced in advance | ±100,000 | 17M | 17% |
| **Total** |   |   |   | **37M** | **37%** |

### Session Execution Mechanics

* **Session 1:** runs for 2 months before TGE with the components in Chapter 13.3. Its claims open when it ends, and that moment is the TGE: 200 OXLY per participant on average.
* **Sessions 2 and 3:** reward users who actually try new products. Dates, requirements and quota are announced before the session starts. The quota follows `participants × target value per participant ÷ OXLY market price when the session starts` and never exceeds the maximum in the table; if the price rises, fewer OXLY are distributed automatically.
* **Independent Sessions:** each session stands alone. Remaining quota is not carried over. Session dates are recorded in the `OxlyAirdrop` contract by the owner before the session starts; sessions never overlap.
* **Holder Multiplier:** participants who still hold or stake the airdrop from an earlier session receive a 2× quota in the next session.
* **Program Completion:** the airdrop program ends after session 3. There is no further airdrop allocation.

## 13.2 Eligibility Requirements

To participate in the airdrop distribution program and qualify to claim rewards, users must complete the following verification steps:

1. ****Account Authorization and Wallet Binding**.** Register through X OAuth authentication, which binds one X account exclusively to one wallet address.
2. ****Social Task Verification**.** Follow Oxly's official X account, connect a Telegram account, and join Oxly's official Telegram community group and announcement channel.
3. ****On-Chain Activity Validation**.** Execute at least one transaction on the Oxly platform.

## 13.3 Components

* **1 · Social Campaign** — Post about Oxly on X. Engagement is counted on days 10, 20, and 30 after approval: **1 OXLY per retweet** and **4 OXLY per unique commenter**.
* **2 · Engage** — Comment on **this week's top 100 posts**: **0.1 OXLY per post** that remains in the final top 100 when the week closes.
* **3 · Tiered Referral** — L1 5 referrals → 1% · L2 20 → 2% · L3 50 → 3% · L4 100 → 5% of referral earnings.
* **4 · Trading Volume** — From session 2, spot volume on BNB Smart Chain per session: 0–1k USDT → 200 · 1k–10k → 800 · >10k → 2,400 OXLY. OXLY pairs count 2×.

| | Name | Formula |
|---|---|---|
| **RC** | ****Social Campaign Reward****<br>*per count (days 10, 20, 30)* | RC = ΔRetweets × 1 OXLY + ΔUnique Commenters × 4 OXLY |
| **RE** | ****Referral Bonus Entitlement****<br>*Σ over all valid referrals* | RE = Level % × Σ (Campaign Reward + Volume Reward) |
| **NB** | ****New Referral Bonus**** | NB = max(0, RE − Bonus Already Received) |

### Validation Criteria and Exclusions (Anti-Sybil & Wash-Trading Filters)

* **Social Interaction Exclusions:** Likes, quote tweets, interactions from the author's own account, and interactions from accounts registered for 1 year or less are not counted. In addition, contributions from a single commenter account are capped at 3 per 24-hour period.
* **Trading Volume Exclusions:** Self-trading, trades between wallets identified as related, and zero-fee volume are excluded from qualifying volume.
* **Per-Session Parameter Adjustment:** All of the above are baseline parameters that may be adjusted for each airdrop session and will be officially announced before the session takes effect.

## 13.4 Claim Mechanics

| Rule | Technical Specification |
|---|---|
| Accumulation Model | **Cumulative Claim Model:** The Oxly system issues an EIP-712 cryptographic signature authorizing a wallet address's total cumulative entitlement; the user claims the difference between that total and the amount already claimed (`Claim = Total Entitlement − Already Claimed`). |
| Scope & Timing | All reward components of a session are combined into a single claim transaction. Claims open **when the session ends** (session 1: at TGE). |
| How to Claim | **Full claim** (100% liquid, no linear vesting) or **Claim & Stake** (`claimAndStake`), which puts the OXLY straight into Oxly Staking to start earning APY. |
| Gas Fee | Paid entirely by the user in BNB when executing the claim transaction on BNB Smart Chain. |
| Claim Deadline | **90 days after claims open**; any reward not claimed by the deadline is **never minted**. |
| Closure & Quota Cap | Once a session's quota is reached, the session closes automatically; rewards earned beyond the session quota are not paid and are not carried over to the next session. |

## 13.5 Anti-Sybil Safeguards

To protect distribution integrity and ensure rewards reach only valid, organic participants, Oxly applies layered verification filters:

* **Identity & Account Age Verification:** One X account bound exclusively to one wallet address through OAuth, with X accounts required to be more than 1 year old.
* **Real Activity Validation:** At least one valid transaction on the Oxly platform is required.
* **Social Interaction Moderation:** Quality review of published comments and a frequency cap of 3 comments per 24 hours per account.
* **Volume Manipulation Filtering:** Automatic exclusion of self-trading, activity between wallets identified as related, and zero-fee volume.

## 13.6 Community-Driven Growth Engine

The Fairlaunch program is strategically designed as Oxly's primary marketing and user acquisition engine. Rather than spending a budget on conventional one-way advertising, Oxly distributes value directly to the community in OXLY, rewarding the network reach and organic growth the community creates itself.

<figure><img src=".gitbook/assets/en-figure-18.svg" alt="figure"><figcaption><p></p></figcaption></figure>

### Community Growth Flywheel

| Growth Mechanism | Strategic Impact on the Ecosystem |
|---|---|
| **Social Campaign** | Turns every participant into an organic content creator. Because rewards depend on real engagement, participants are motivated to produce high-quality posts that people want to share. |
| **Weekly Top 100** | A public leaderboard updated every Monday that focuses community attention and visibility on the best-performing posts. |
| **Engage Mechanism** | Concentrates conversation about Oxly in a given week and set of post threads—a concentrated interaction pattern that naturally triggers trending-topic algorithms. |
| **Tiered Referral System** | Provides a sustained, long-term incentive for participants to invite and educate new users into the ecosystem. |
| **Trading Volume Incentive** | Converts new users arriving through the community into active traders who contribute directly to market liquidity and protocol buyback funding. |

### Targets and Value per Participant

Participant growth never increases supply: session quotas are locked by the contract, so more participants simply share the same quota.

| Session | Expected participants | Max. quota | Average per participant | Value at the $0.025 reference price |
|---|---:|---:|---:|---:|
| 1 | 40,000 | 8M | 200 OXLY | ±$5 |
| 2 | ±50,000 | 12M | ±240 OXLY | ±$6 |
| 3 | ±100,000 | 17M | ±170 OXLY | ±$4 |

Distribution is not equal: more active participants receive more. Quotas for sessions 2 and 3 are set from the market price when the session starts, so the figures above are illustrative.

### Session 1 Size and Buy-Side Demand

Session 1 is sized to the demand for OXLY in the first month. If 50% of recipients sell, ±4M OXLY reaches the market. To absorb it, buy-side demand is live from day one of TGE:

| Source of demand | Assumption | OXLY |
|---|---|---:|
| Gas Staking tiers 1–2 | 500 traders × 1,500–7,500 | ±1.5–3M |
| Launchpad fees | 5–10 projects × 50,000 | ±250–500K |
| Listing fees | 5–10 projects × 50,000 | ±250–500K |
| **Total** |   | **±2–4M** |

The other half is held or staked (Claim & Stake), giving a healthy initial circulating supply.

## 13.7 Distribution Designed to Mitigate Selling Pressure

| Distribution Design Feature | How It Mitigates Concentrated Selling |
|---|---|
| **Earned, Not Given** | Every OXLY is earned through real participation and contribution, so participants value their holdings more and are less likely to sell impulsively at any price. |
| **Phased Release** | Rewards accrue in stages (day 10/20/30 counts, weekly Engage, per-session volume), preventing large amounts of supply from entering the market all at once. |
| **Full Claim, Once** | The airdrop is 100% liquid when claimed with no linear vesting, so selling pressure happens once instead of dragging on; claims spread naturally over the 90-day window. |
| **Claim & Stake** | Participants can stake their airdrop straight away for up to 24% APY, and holders receive a 2× multiplier in the next session. |
| **Decentralized Distribution** | Tokens are spread across a broad retail holder base rather than concentrated in a handful of large (whale) wallets. |
| **Holding Incentives** | Holders have strong reasons to keep their tokens: up to 24% APY staking, trading fee discounts, and OXG gas quota. |
| **A Short Program** | Only 3 sessions. Session 1 is small (8M); sessions 2 and 3 go to real product users, with quotas that shrink automatically if the OXLY price rises. |
| **Ongoing Buyback Support** | 80% of spot trading fee revenue is consistently allocated to buying back OXLY on the open market. |
