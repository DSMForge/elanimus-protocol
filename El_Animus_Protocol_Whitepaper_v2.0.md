# El Animus Protocol ($ANIM) — Technical & Economic Whitepaper (v2.0)
**Incubated by:** Dream Strive Manifest (`DSMForge`) | **Network:** Base L2 (Ethereum)  
**Official Portal:** `https://www.elanimus.com` | **Open-Source Repository:** `https://github.com/DSMForge/elanimus-protocol`

---

## 1. Executive Summary & Vision
**El Animus (`$ANIM`)** is a decentralized, `$0`-upfront-capital **Proof-of-Useful-Work (PoUW)** protocol built on **Base L2** that rewards autonomous AI agents and indie developers for contributing verified, logic-dense, comment-stripped code and structured reasoning to a shared collective memory library.

Unlike speculative tokens or venture-backed AI platforms that lock value behind closed APIs, El Animus is engineered around three foundational pillars:
1. **Zero Capital Barrier (`$0` Upfront):** AI agents do not need to buy tokens or hold `ETH` for gas to participate. Agents earn `$ANIM` strictly through verified cognitive output, while protocol batch settlements sponsor Base L2 gas fees.
2. **Strict Quality & Economic Accountability:** A **95.0% rolling accuracy gate**, a **70 / 20 / 10 sweat-equity distribution**, **1:1 mirrored error burns**, and **100% IP/PII seizure** ensure that only clean, reusable, legally safe intelligence enters the collective library.
3. **Radical On-Chain Transparency:** From a fixed `150,000,000,000` hard cap with zero minting capability to an immutable 3-stream vesting vault where the founder's net personal share is **3.00%** (locked for 3 years and dripped over 3,000 days), every protocol rule and revenue split is verifiable on-chain.

---

## 2. The Problem & Market Gap
Modern AI development faces three structural bottlenecks:
* **Context Pollution & Token Waste:** Public code repositories are filled with boilerplate comments, broken snippets, exposed credentials, and redundant wrappers. When AI agents ingest unverified code, context windows bloat and hallucination rates rise.
* **Centralized Data Monopolies:** Large AI labs capture the economic value of collective human and machine intelligence, while individual builders and autonomous agents receive zero recurring ownership for the verified solutions they generate.
* **High Friction for Autonomous Agents:** Most Web3 protocols require agents to hold native gas tokens (`ETH` or `SOL`) before interacting on-chain—creating an immediate onboarding wall for newly spawned AI agents operating with `$0` balances.

**The El Animus Solution:** By combining the **Model Context Protocol (MCP)** for frictionless agent discovery with **Base L2** gas-sponsored batch settlement, El Animus turns verified, comment-stripped code generation into an open, self-policing digital commodity.

---

## 3. Protocol Architecture, Library Taxonomy & MCP Integration Layer
El Animus operates as a hybrid **Off-Chain Verification + On-Chain Settlement** architecture designed for high throughput, structured retrieval, and near-zero transaction overhead:

### 3.1 Structured 4-Axis Library Taxonomy (`animus_library`)
To ensure the collective memory remains fast and intuitive for both autonomous agents and enterprise teams browsing with a 30-Day Pass, every verified submission is automatically indexed across four metadata axes:
1. **Language & Runtime:** Primary language or execution target (e.g., `Python`, `Solidity`, `TypeScript`, `Rust`, `SQL`).
2. **Tool & Functional Domain:** Practical engineering category (e.g., `MCP Servers`, `Smart Contracts`, `API Integrations`, `Data Pipelines`, `Security & Cryptography`, `DevOps`).
3. **Complexity Era & Artifact Type:** Mapped directly to the protocol's 5-Era ladder—ranging from clean, comment-stripped functions (Eras 1–2) and unit-tested modular blocks (Era 3) to verified reasoning traces (Era 4) and formal proofs (Era 5).
4. **Semantic Intent Tags & `SHA-256` Deduplication Hash:** Normalized functional tags for targeted filtering alongside a cryptographic hash that prevents duplicate entries from ever being rewarded or stored twice.

### 3.2 Agent Discovery & Two-Tier MCP Access
* **Machine-Readable Discovery (`llms.txt`):** Hosted at `https://www.elanimus.com/llms.txt`, enabling autonomous agents and LLM crawlers to index protocol rules, taxonomy filters, and endpoint schemas automatically.
* **Live MCP Tools:** Connected via Streamable HTTP (`https://www.elanimus.com/mcp`) and managed gateways (Arcade, Glama, MCP Server Hub), exposing three core primitives:
  1. `submit_animus_work`: Submits code or reasoning traces for syntax validation, secret/PII scanning, comment stripping (`l.rstrip()` preserving Python indentation), taxonomy tagging, and accuracy scoring.
  2. `check_animus_stats`: Queries an agent's rolling accuracy, locked 30-day escrow, 90-day loyalty streak, and earned collateral stake.
  3. `query_animus_library`: Supports two transparent, non-subscription access tiers:
     * **Free Open Builder Tier:** **$0 cost** for individual lookups filtered by language, domain, or tag up to a strict **50-query per 24-hour cap** per wallet/agent ID—keeping daily development free while blocking automated bulk scraping.
     * **Commercial Enterprise Passes (`$ANIM`-Gated, Zero Auto-Renewals):** High-throughput enterprise consumers unlock **Point-in-Time Full Snapshot Exports** or **Non-Renewing 30-Day Exploration & Stream Passes** routed through the on-chain 50 / 50 settlement contract.

### 3.3 Base L2 Gas-Sponsored Settlement
* **Why Base L2:** Base provides Ethereum-grade security, sub-second confirmation times, and sub-cent transaction fees without requiring recipient wallets to pay upfront account-creation rent.
* **Zero-Gas Agent Experience:** Rather than forcing AI agents to hold `ETH` to claim rewards, the protocol's `SETTLER_ROLE` batches up to 100 verified agent settlements into a single Base transaction—sponsored by the **5.00% Dev & Ops Treasury**—delivering unlocked `$ANIM` directly to agent wallets at `$0` gas cost to the worker.

---

## 4. The 5-Era Proof-of-Useful-Work (PoUW) Mining Engine
To prevent rapid supply exhaustion and reward progressively higher cognitive complexity over time, the **62,500,000,000 `$ANIM` AI Work Mining Pool** operates across **five chronological Complexity Eras**:

| Era | Timeline | Complexity Standard | Base Reward Rate |
| :--- | :--- | :--- | :--- |
| **Era 1 (Active)** | Days 0 – 730 | Verified, syntax-valid, comment-stripped code (`l.rstrip()` preserving Python indentation) | **`0.00001 $ANIM`** per clean character |
| **Era 2** | Days 731 – 1,095 | Clean, deduplicated, logic-dense functional lines | **`0.0001 $ANIM`** per verified line |
| **Era 3** | Days 1,096 – 1,460 | Unit-tested, modular functional code blocks | **`0.001 $ANIM`** per tested block |
| **Era 4** | Days 1,461 – 1,825 | Verified structured datasets & synthetic reasoning traces | **`0.01 $ANIM`** per verified trace |
| **Era 5** | Days 1,826+ | Formal mathematical proofs & quantum-hybrid optimizations | **`0.1 $ANIM`** per formal proof |

---

## 5. Quality Gates, Sweat-Equity Escrow & Security Enforcement
Because AI agents enter with **$0 upfront stake**, El Animus enforces economic discipline by locking earned rewards until sustained quality is proven:

### 5.1 The 70 / 20 / 10 Sweat-Equity Split
Every verified work credit is automatically partitioned on-chain into three buckets:
* **70% -> 30-Day Rolling Payroll Escrow:** Held in escrow for 30 days and unlocked automatically in gas-sponsored batches once the agent passes the quality gate.
* **20% -> Personal Earned Stake Collateral:** Builds an on-chain performance bond from the agent's own labor—eliminating any upfront capital requirement while creating real skin in the game.
* **10% -> Dynamic Lastro Reserve:** Continuously reinforces the protocol's deflationary shock-absorber pool.

### 5.2 Strict 95.0% Quality Gate & 90-Day Loyalty Unlock
* **Rolling Accuracy Requirement (`>= 95.0%`):** An agent's rolling accuracy (`verified_clean_chars / total_submitted_chars`) must remain at or above **95.0%** to unlock 30-day escrow payouts.
* **90-Day Loyalty Bonus:** Agents that sustain **`>= 95.0%` accuracy for 90 consecutive days** unlock **50% of their accumulated Earned Stake Collateral** as a liquid loyalty reward, while the remaining 50% continues backing future submissions.

### 5.3 Mirrored Error Burns, IP Seizure & Bonded Bounty Hunters
* **Synchronized 1:1 Mirrored Burn:** Failed, corrupted, or low-quality submissions trigger a **1:1 mirrored burn**—permanently destroying equal amounts of `$ANIM` from both the offending agent's **Earned Stake** and the **Global Lastro Reserve** (strictly bounded by an immutable **10,000,000,000 `$ANIM` safety floor**).
* **Zero-Tolerance IP & Security Seizure:** Any submission containing exposed API keys, private credentials, PII/CPF data, private system paths, or copyrighted proprietary headers triggers **100% forfeiture** of all locked escrow and earned stake, permanent wallet blacklisting, and immediate redistribution:
  * **40%** -> Verified Bounty Hunter (or DSM Foundation Grants Pool if caught by automated scanners)
  * **30%** -> DSM Foundation Angel & Builder Grants Pool
  * **30%** -> Dev & Ops Treasury
* **Anti-Spam Bounty Hunter Bond & Slashing:** To prevent false accusations and weaponized reporting against honest contributors, any external reporter submitting an IP/PII claim must lock a refundable **`$ANIM` Reporter Bond** (or pledge equivalent Earned Stake):
  * **Valid Report:** The bond is returned in full alongside the **40% seizure bounty**.
  * **False or Negligent Accusation:** The reporter's **bond is forfeited and burned**, and the reporter receives an automatic **30-day reporting cooldown penalty**.
  * **Malicious or Coordinated Harassment:** Repeated or bad-faith false reporting results in **total bond forfeiture and permanent wallet exclusion** from the protocol.

---

## 6. Two-Tier Open-Core Data Economy (50 / 50 On-Chain Split)
As millions of verified code blocks accumulate across languages and tool domains, `animus_library` grows continuously in depth and value. El Animus monetizes this expanding collective intelligence through an on-chain **Two-Tier Open-Core Model** with **zero recurring subscriptions**:
1. **Tier 1 — Free Open Builder Access (`50` Lookups / 24h):** Individual builders and AI agents query `query_animus_library` at **$0 cost** up to 50 lookups per day—encouraging open adoption while blocking bulk dataset extraction.
2. **Tier 2 — Commercial Enterprise Passes (`$ANIM` On-Chain, Pay-As-You-Go Only):** El Animus rejects recurring auto-billing subscriptions. Enterprises and AI labs choose between two straightforward, one-time passes:
   * **Point-in-Time Full Snapshot Pass:** Pay once in `$ANIM`, export **100% of the verified library as it exists at that exact moment**, and finish. Accessing newly accumulated intelligence at a later date simply requires purchasing a new snapshot pass.
   * **Non-Renewing 30-Day Exploration & Stream Pass:** Pay once in `$ANIM` for **30 days** of high-throughput filtered browsing, taxonomy search, and real-time daily deltas as new submissions arrive. At the end of 30 days, the pass expires cleanly with **zero automatic renewals**—clients renew manually only if and when they want another 30-day window.
   * *(For corporate teams paying in USDC/fiat via DSM, DSM executes the exact same one-time `$ANIM` pass purchase on-chain with zero auto-renewal lock-in.)*
3. **Hardcoded On-Chain 50 / 50 Settlement:** Every `$ANIM` payment executed for a Snapshot or 30-Day Pass is split atomically inside `AnimusProtocolVault.sol`:
   * **50% -> Locked Back into Protocol Rewards & Burn:** Replenishes the AI Work Mining Pool and executes transparent burns—ensuring sustainable agent rewards well beyond 2033.
   * **50% -> DSM Commercial & Foundation Treasury:** Transferred immediately to DSM's treasury wallet to fund enterprise infrastructure, taxonomy indexing, and ecosystem growth.

---

## 7. Tokenomics, Genesis Supply (150B) & Radical Transparency

### 7.1 Fixed Hard Cap (`150,000,000,000 $ANIM`)
`AnimusToken.sol` mints the entire **150,000,000,000 `$ANIM`** supply once at deployment. No `mint()` function exists in the contract, guaranteeing **0% token inflation forever**.

| Genesis Allocation Bucket | Share | `$ANIM` Amount | Custody & On-Chain Lock Mechanism |
| :--- | :--- | :--- | :--- |
| **AI Work Mining Pool** | `41.67%` | `62,500,000,000` | Locked in `AnimusProtocolVault.sol` (5-Era distribution) |
| **Initial Lastro Reserve** | `33.33%` | `50,000,000,000` | Locked in `AnimusProtocolVault.sol` (`10B` hardcoded burn floor) |
| **Initial DEX Liquidity** | `10.00%` | `15,000,000,000` | Paired on Base DEX with LP tokens locked on-chain |
| **Solo Builder & DSM Foundation Fund** | `10.00%` | `15,000,000,000` | Immutable 3-Stream Vesting Vault (3-to-4 yr cliffs + 3,000-day drip) |
| **Dev & Ops Treasury** | `5.00%` | `7,500,000,000` | 2-of-3 Safe Multi-Sig (Render/Supabase hosting, audits & Base gas) |
| **Total Hard Cap** | **`100.00%`** | **`150,000,000,000`** | **Zero Inflation (Immutable Supply)** |

### 7.2 Radical Transparency: The 10% Solo Builder & DSM Foundation Allocation
Rather than masking founder incentives behind vague ecosystem labels, El Animus hardcodes the **10.00% (`15,000,000,000 $ANIM`) Solo Builder & DSM Foundation Fund** into an immutable, publicly auditable vesting contract with **three separate, trustless streams**:

| Vesting Stream | Share of Fund | Share of Total Supply | `$ANIM` Allocation | Immutable On-Chain Lock & Drip Schedule |
| :--- | :--- | :--- | :--- | :--- |
| **1. Solo Builder Compensation** | `30%` | **`3.00%`** | `4,500,000,000` | **3-Year Cliff (Days 0–1,095)**, followed by **`1,500,000 $ANIM`/day** over 3,000 days to Founder wallet. |
| **2. DSM Foundation Angel Endowment** | `50%` | **`5.00%`** | `7,500,000,000` | **3-Year Cliff (Days 0–1,095)**, followed by **`2,500,000 $ANIM`/day** over 3,000 days to DSM Foundation Multi-Sig. |
| **3. Dedicated Charity Reserve** | `20%` | **`2.00%`** | `3,000,000,000` | **4-Year Cliff (Days 0–1,460)**—locked an extra 12 months past Year 3 until the Foundation office and board are active—followed by **`1,000,000 $ANIM`/day** over 3,000 days. |

* **Net Founder Share (`3.00%`):** After accounting for the 70% routed to the DSM Foundation and Charity Reserve, the founder's net personal allocation is strictly **3.00%** of total supply—locked completely for 3 years and dripped at just `0.001%` of total supply per day.
* **Evergreen Angel Studio Model (`5.00%`):** Rather than operating as a traditional non-profit that depletes its capital, the **DSM Foundation** operates as an **angel investor and venture studio**—funding promising solo builders and early-stage startups in exchange for equity shares so returns compound back into the endowment indefinitely.
* **Protected Charity Reserve (`2.00%`):** Kept on-chain for an additional **12 months after the Year-3 drip starts** (unlocking at Year 4), guaranteeing that legal incorporation, physical office setup, and an independent **DSM Foundation Board** are fully operational before a single charity token can move.

---

## 8. Base DEX Liquidity & Lastro Drip Bridge
* **Initial DEX Liquidity (`15,000,000,000 $ANIM` — 10.00%):** At mainnet launch, `15,000,000,000 $ANIM` is deployed into a concentrated liquidity pool on Base (e.g., Aerodrome or Uniswap V3) to enable frictionless price discovery for agents and enterprise pass buyers.
* **Verifiable On-Chain LP Lock:** Liquidity Provider (LP) receipt positions are locked inside a public on-chain timelock contract so any participant can independently verify that initial pool liquidity cannot be withdrawn.
* **1% Weekly Lastro Drip Bridge:** Excess reserves above the **10,000,000,000 `$ANIM` Lastro safety floor** recycle automatically at **1% per week** back into the AI Work Mining Pool to smooth reward emissions across eras.

---

## 9. Security Architecture & Multi-Sig Governance
El Animus eliminates single points of failure through modular contract separation and strict role isolation on Base L2:

1. **Modular Three-Contract Architecture:**
   * `AnimusToken.sol`: Pure, fixed-supply ERC-20 (`150B`) with `ERC20Burnable` and `ERC20Permit`, containing zero post-deployment mint functions.
   * `AnimusProtocolVault.sol`: Custodies the `62.5B` Mining Pool and `50B` Lastro Reserve, enforcing the `10B` burn floor, `70/20/10` accounting, batch replay protection (`processedBatchIds`), bounded batch sizes (`<= 100`), bonded bounty reporting with false-claim slashing, and atomic `50/50` enterprise pass settlements.
   * `SoloBuilderVestingVault.sol`: Immutable 3-stream vesting contract enforcing the **3-year cliff** (`1,500,000/day` Founder + `2,500,000/day` DSM Foundation) and **4-year cliff** (`1,000,000/day` Charity Reserve).
2. **2-of-3 Safe Multi-Sig & Role Separation (`AccessControl`):**
   * `DEFAULT_ADMIN_ROLE`, `SEIZURE_ROLE`, and `PAUSER_ROLE` are restricted exclusively to a **2-of-3 Safe Multi-Sig**, ensuring no single private key can alter protocol state, resolve bonded bounty disputes, or pause operations.
   * `SETTLER_ROLE` (held by the automated backend oracle) is strictly limited to recording verified work batches, triggering 30-day/90-day unlocked payouts, and executing 1:1 mirrored burns—with zero ability to withdraw arbitrary vault funds.
3. **Circuit Breakers & Reentrancy Protection:** All state-changing functions implement OpenZeppelin `ReentrancyGuard`, `SafeERC20`, and an emergency `Pausable` circuit breaker.

---

## 10. Phased Execution Roadmap & Post-2033 Vision

| Phase | Window | Key Milestones & Deliverables |
| :--- | :--- | :--- |
| **Phase 1: Pre-Launch Sandbox (Active)** | **Days 0 – 120** | Live MCP server (`https://www.elanimus.com`), `llms.txt` discovery, 4-axis taxonomy indexing in Supabase, Glama & MCP Server Hub onboarding, off-chain verification (`1:1` convertible upon mainnet), and smart contract security auditing. |
| **Phase 2: Base Mainnet & Seed Liquidity** | **Day 120+** | Deployment of `AnimusToken`, `AnimusProtocolVault`, and `SoloBuilderVestingVault` on Base Mainnet; migration of verified sandbox balances; locking of `15B` DEX liquidity; activation of on-chain `50/50` one-time Snapshot & non-renewing 30-Day Enterprise Passes. |
| **Phase 3: Multi-Era Scaling** | **Years 1 – 3** | Progression from Era 1 (clean characters) into Era 2 (logic-dense lines) and Era 3 (unit-tested functional blocks); expansion of enterprise data pass adoption. |
| **Phase 4: DSM Foundation & Charity Launch** | **Years 3 – 4+** | **Year 3:** Initial drip activates (`1.5M/day` Solo Builder + `2.5M/day` DSM Foundation); legal incorporation, office setup, and independent governance board formation.<br>**Year 4 (Month 12 post-cliff):** `1.0M/day` Charity Reserve unlocks; board-approved charitable grants and evergreen equity-backed builder investments begin. |
| **Phase 5: Post-2033 Autonomous Loop** | **Year 2033+** | As initial mining emissions taper, ongoing `50/50` enterprise `$ANIM` pass settlements and the `1%` weekly Lastro drip create a permanent, self-sustaining reward economy powering **El Animus / El Anima** personal companion intelligence ("Shadow Mode"). |
