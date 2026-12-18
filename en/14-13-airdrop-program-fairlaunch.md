# 13 Airdrop Program (Fairlaunch)

## 13.1 Overview

**37,000,000 OXLY** (37% of supply) is distributed to the community across **3 sessions**, each with a maximum quota enforced by the `OxlyAirdrop` contract. TGE is the start of session 1: the OXLY/USDT market, Oxly Staking and Gas Staking open that day, and circulating supply starts at 0 and grows as people claim. The program is kept short so the market is not continuously flooded with free tokens.

<figure><img src=".gitbook/assets/en-figure-17.svg" alt="Airdrop quota per session, 37 million OXLY in total"><figcaption><p>Airdrop quota per session, 37 million OXLY in total</p></figcaption></figure>

| Session | Focus | Timing | Expected participants | Max. quota | Share of supply |
|---|---|---|---:|---:|---:|
| 1 | Community: tasks on X (Twitter) | 2 months from TGE; claims open from the start of the session | 40,000 | 8M | 8% |
| 2 | Product: using a new Oxly feature, e.g. Perpetual | Not decided yet | ±50,000 | 12M | 12% |
| 3 | The next product | Not decided yet | ±100,000 | 17M | 17% |
| **Total** |   |   |   | **37M** | **37%** |

### Session Execution Mechanics

* **Session 1:** starts at TGE and runs for 2 months with the components in Chapter 13.3, 200 OXLY per participant on average. Every count that passes can be claimed right away, so participants can trade or stake their OXLY immediately. If the 8M quota fills up earlier, session 1 ends at once.
* **Sessions 2 and 3:** reward users who actually try new products. Their model and timing are not decided yet; dates, requirements and quota are announced before the session starts. The quota follows `participants × target value per participant ÷ OXLY market price when the session starts` and never exceeds the maximum in the table; if the price rises, fewer OXLY are distributed automatically.
* **Independent Sessions:** each session stands alone. Remaining quota is not carried over. Session dates are recorded in the `OxlyAirdrop` contract by the owner before the session starts; sessions never overlap.
* **Holder Multiplier:** participants who still hold or stake the airdrop from an earlier session receive a 2× quota in the next session.
* **Program Completion:** the airdrop program ends after session 3. There is no further airdrop allocation.

## 13.2 Eligibility Requirements

Requirements 1 and 2 are the **main requirements**: until they are complete, a participant cannot submit posts, earns no Engage rewards, and their referral link is not active. Requirement 3 is only needed before claiming.

1. ****Account Authorization and Wallet Binding**.** Register through X OAuth authentication, which binds one X account exclusively to one wallet address. The X account must be more than 1 year old.
2. ****Social Task Verification**.** Follow Oxly's official X account, connect a Telegram account, and join Oxly's official Telegram community group and announcement channel.
3. ****A Trade Before Claiming**.** Execute at least one trade on Oxly before the first claim. Rewards keep accruing before that trade is made.

## 13.3 Components

* **1 · Social Campaign** — Post about Oxly on X. Engagement is counted on days 10, 20, and 30 after the post is submitted: **1 OXLY per retweet** and **4 OXLY per unique commenter**, the same for every account. Posts are reviewed automatically (rules + AI); unclear posts are decided by an admin, and a small sample of approved posts is re-checked by an admin.
* **2 · Engage** — Comment on **this week's top 100 posts**: **0.1 OXLY per post** that remains in the final top 100 when the week closes. Only for participants who have completed the main requirements.
* **3 · Tiered Referral** — L1 5 referrals → 2% · L2 20 → 4% · L3 50 → 6% · L4 100 → 10% of referral earnings. The bonus is paid from the session quota and never reduces the invited friend's reward.
* **4 · Trading Volume** — Planned for the product sessions (sessions 2 and 3, not decided yet), spot volume on BNB Smart Chain per session: 0–1k USDT → 200 · 1k–10k → 800 · >10k → 2,400 OXLY. OXLY pairs count 2×.

| | Name | Formula |
|---|---|---|
| **RC** | ****Social Campaign Reward****<br>*per count (days 10, 20, 30)* | RC = ΔRetweets × 1 OXLY + ΔUnique Commenters × 4 OXLY |
| **RE** | ****Referral Bonus Entitlement****<br>*Σ over all valid referrals* | RE = Level % × Σ (Campaign Reward + Volume Reward) |
| **NB** | ****New Referral Bonus**** | NB = max(0, RE − Bonus Already Received) |

### Validation Criteria and Exclusions (Anti-Sybil & Wash-Trading Filters)

* **Social Interaction Exclusions:** Likes, quote tweets, interactions from the author's own account, and interactions from accounts registered for 1 year or less are not counted. In addition, contributions from a single commenter account are capped at 3 per 24-hour period.
* **Trading Volume Exclusions:** Self-trading, trades between wallets identified as related, and zero-fee volume are excluded from qualifying volume.
* **Per-Participant Caps:** per session at most **2,000 OXLY** from Social Campaign + Engage, and a separate **2,000 OXLY** from the Referral bonus.
* **Per-Session Parameter Adjustment:** All of the above are baseline parameters that may be adjusted for each airdrop session and will be officially announced before the session takes effect.

## 13.4 Claim Mechanics

| Rule | Technical Specification |
|---|---|
| Accumulation Model | **Cumulative Claim Model:** The Oxly system issues an EIP-712 cryptographic signature authorizing a wallet address's total cumulative entitlement; the user claims the difference between that total and the amount already claimed (`Claim = Total Entitlement − Already Claimed`). |
| Scope & Timing | All reward components of a session are combined into a single claim transaction. Claims open **from the start of the session**: every count that passes can be claimed right away, and participants may claim many times. |
| How to Claim | **Full claim** (100% liquid, no linear vesting) or **Claim & Stake** (`claimAndStake`), which puts the OXLY straight into Oxly Staking to start earning APY. |
| Gas Fee | Paid entirely by the user in BNB when executing the claim transaction on BNB Smart Chain. |
| Claim Deadline | Open until **90 days after the session ends**; any reward not claimed by the deadline is **never minted**. |
| Closure & Quota Cap | Once a session's quota is full, the session ends at once: post submission closes and the system ends the session in the contract automatically. A credit that does not fit in the remaining quota or the participant cap is **not paid at all** (not partially), and is not carried over to the next session. Posts submitted before the session ends are still counted up to day 30 while quota remains. |

## 13.5 Anti-Sybil Safeguards

To protect distribution integrity and ensure rewards reach only valid, organic participants, Oxly applies layered verification filters:

* **Identity & Account Age Verification:** One X account bound exclusively to one wallet address through OAuth, with X accounts required to be more than 1 year old.
* **Real Activity Validation:** At least one trade on Oxly is required before claiming.
* **Social Interaction Moderation:** Automatic post review with AI and admins, quality review of published comments and a frequency cap of 3 comments per 24 hours per account.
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
| **Full Claim, Spread Out** | The airdrop is 100% liquid when claimed with no linear vesting. Rewards appear per count (days 10/20/30), so claims spread naturally over the session and the 90 days after it instead of piling up on one day. |
| **Claim & Stake** | Participants can stake their airdrop straight away for up to 24% APY, and holders receive a 2× multiplier in the next session. |
| **Decentralized Distribution** | Tokens are spread across a broad retail holder base rather than concentrated in a handful of large (whale) wallets. |
| **Holding Incentives** | Holders have strong reasons to keep their tokens: up to 24% APY staking, trading fee discounts, and OXG gas quota. |
| **A Short Program** | Only 3 sessions. Session 1 is small (8M); sessions 2 and 3 go to real product users, with quotas that shrink automatically if the OXLY price rises. |
| **Ongoing Buyback Support** | 80% of spot trading fee revenue is consistently allocated to buying back OXLY on the open market. |
