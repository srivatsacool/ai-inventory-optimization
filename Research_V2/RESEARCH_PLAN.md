# Research V2 | AI inventory optimization

**Detailed research and execution plan** · Version 1.0 (Locked) · 30 December 2026  
**Target journal** International Journal of Production Economics (IJPE)  
**Current stage** Protocol v1.0 is locked and ready for Stage 1 implementation. The initial literature review is complete. No V2 model has been fitted or evaluated. The proposed contribution remains to be tested.

## 1. Scope and decisions

**Selected paper title**  
*Decision-Aware Demand Forecasting for Retail Inventory Optimization Under Service Constraints: An LLM-Based Approach to SKU-Level Forecasting Model Selection*

**Main question**  
When three local language models independently select demand forecasts for each SKU at each store, how do their inventory costs and service levels compare? The main comparison is against the lowest-cost method that met the same 95% fill requirement for that SKU and store during validation.

**Companion question**  
When a retailer uses one method across a whole dataset, how much does it gain or lose by selecting on past simulated inventory cost instead of forecast accuracy? How do service requirements and ordering frequency change the answer?

**Prior evidence.** [Ono et al. (2026)](https://doi.org/10.1080/21681015.2026.2750831) train models to select forecasters by accuracy or cost on M5 product–state series and report both cycle service and unit fill. [Theodorou et al. (2025)](https://doi.org/10.1016/j.ejor.2024.12.033) vary costs and review periods on M5. [Alshareef (2026)](https://doi.org/10.1080/23311975.2026.2776993) finds alignment under default assumptions but ranking reversals under low shortage penalties. [Wei et al. (2025)](https://arxiv.org/abs/2504.02119) study LLM selection of time-series forecasting models. Here each LLM receives measured inventory outcomes for the available methods and selects one for a specific replenishment policy. See the [literature review](outputs/forecast-selection-inventory.md) and [source checks](outputs/forecast-selection-inventory.provenance.md). This revision promotes the LLM comparison from the review’s proposed exploratory role to a core test. Priority over existing work remains unproven.

**Design B.** Compare IBM Granite 4.0 H-1B, Qwen3.5-2B and SmolLM3-3B on identical decisions. Each is a Decision LLM. The three models choose among the existing forecasting methods. The study evaluates each selector independently, with no vote or ensemble.

**Proposed contribution.** On two retail datasets, measure what it costs to choose a method before future sales are known. Lead with item-store selection by three independent Decision LLMs versus simple rules (RQ5). Independently compare unrestricted portfolio choices by accuracy and cost (RQ2), then screen by pooled validation fill. Count when this changes the choice or rules out every candidate. Update forecasts weekly while comparing daily and weekly ordering. Explain cost differences through the period each order must cover, stock held and units lost. Report simulated differences in normalized units. They do not establish realized savings.

| Decision | V2 plan | Status |
|---|---|---|
| Project boundary | Everything new goes under `Research_V2/`. V1 remains read-only. | Fixed |
| Datasets | Walmart M5 and Store Item Demand only | Fixed |
| Forecasting methods | All 12 methods evaluated in V1 plus LightGBM and XGBoost | Fixed |
| Decision LLMs (Design B) | Each of the three models selects one forecasting method per SKU, store, ordering schedule and service condition. No task-specific training. | Core |
| Persistence | Save every fit used in the research and the state needed for methods without weights | Fixed |
| Compute | One laptop, GPU first, resumable work, no cloud requirement | Fixed |
| Population | 500 series per dataset, matching V1 scale | Retained |
| Forecast cadence | One forecast every seven days using expanding history | Retained |
| Forecast length | 28 daily predictions per origin | Retained |
| Evaluation | 12 weekly origins instead of eight. Match first-week errors to operating days. Retain 14- and 28-day diagnostics. | Proposed |
| Inventory | Daily and weekly order-up-to review, each with the same 27 settings | Proposed |
| Other assumptions | Daily univariate sales, lost sales, normalized costs, seed 42, six forecast metrics | Retained |

**V1 takeaway.** Greater model complexity and improved forecasting accuracy do not guarantee superior inventory performance or lower operational costs.

On Store Item Demand, LSTM had lower forecast error, yet the moving average cost 7.25% less under the same simulated replenishment policy. This is a conditional comparison in normalized cost units. It does not establish realized savings. See the [V1 results](../09_reports/final/data/final_number_sheet.csv).

**Two core decisions.** For each dataset, lead with daily review, L = 7, H = 1, P = 5 and nominal safety of 95%. RQ5 selects one method per SKU and store from those filling at least 95% of that pair’s validation demand. RQ2 selects one method for the entire panel under each ranking rule without a service screen. Neither the safety setting nor validation fill guarantees future service.

**Descriptive comparators.** Benchmark the frozen choices against COMB_TOP3, a forecast combination for RQ5 and RQ2, and META_LGBM, a supervised non-LLM selector for RQ5. Neither combines LLM votes or changes the core contrasts.

## 2. Keep V1 intact

- Treat the existing raw files as read-only inputs. Record relative paths, file sizes and SHA-256 hashes in a V2 manifest. Do not move or duplicate the source data.
- Do not run V1 notebooks or scripts that write outputs in place. Reuse relevant logic through isolated V2 modules with explicit input and output paths. Review changes against V1 before testing.
- Keep new environments, caches, temporary files, checkpoints, reports and logs inside V2. Leave root requirements, ignore rules, website, Streamlit, published report and evidence files untouched.
- Resolve every output path before writing. Refuse a path outside the V2 root, including through links. Give each run an immutable ID. Resume only when input, code and configuration hashes match.
- Preserve the V1 results as historical reference. Do not tune V2 to reproduce the old winners. Never reuse V1 test scores as model-selection inputs.

### Planned layout

The plan and literature review exist. The remaining entries describe later work.

```text
Research_V2/
  RESEARCH_PLAN.md
  outputs/                    Literature review, evidence notes and source checks
  README.md                   Setup, run, resume and inference instructions
  config/                     Experiment, methods, splits and policy definitions
  environment/                Dependency lock and hardware record
  data/                       Manifests, selected IDs, derived panels and splits
  src/                        Data, forecasting, calibration, simulation and evaluation
  notebooks/                  Exploration and paper figures using saved results
  tests/                      Temporal, numerical, persistence and integration checks
  runs/<run_id>/              Manifest, timings, logs and resumable task ledger
  models/<run_id>/            Training, calibration, evaluation and final artifacts
  forecasts/<run_id>/         Predictions and calibration residuals
  decisions/<run_id>/         Frozen selector inputs, responses, assignments and audit records
  results/<run_id>/           Metrics, simulation summaries and uncertainty estimates
  paper/                      Manuscript, bibliography, tables and figures
```

Before generating artifacts, add V2-local ignore rules for large data, environments and checkpoints. Verify that the parent repository's existing ignore rules permit tracking the V2 code and small configuration files. Package large artifacts separately with checksums.

## 3. Research questions and outcomes

| Question | Main evidence | Interpretation |
|---|---|---|
| RQ1. Do the two boosted trees improve forecast quality? | Paired MASE and MAE differences against Moving Average and global LSTM on each panel | Secondary benchmark. Estimate effect size and uncertainty. Treat small differences cautiously. |
| RQ2 (core). How does the selection rule affect inventory cost and service? | First compare unrestricted choices on matched validation days. Then apply a common fill constraint. | Report signed cost differences, service and lost units. Either choice may win. |
| RQ3. How does ordering frequency affect the comparison? | Evaluate each method under both schedules, then compare methods chosen separately for each schedule. | Separate the effect of review frequency from changing the selected method. |
| RQ4. When do conclusions change? | Lead time, penalty, safety setting, horizon and training-defined M5 demand groups | Treat subgroup and grid results as exploratory. |
| RQ5 (core). How does each Decision LLM perform against simple item-store selectors and the other two LLMs? | Compare each first with minimum validation cost at 95% item-store fill under daily review, then with minimum MASE, unrestricted selection and weekly ordering. | Estimate cost and service changes within each dataset. Compare all three LLM pairs separately as secondary contrasts. |

**Matched selection window.** For all panel and item-store rules, use the issues of 15, 22 and 29 December 2015 and 5 January 2016. Score only targets 1–7 of each issue for MASE, once per date, against cost and fill from the same 28 continuous operating days (15 December–11 January inclusive). Keep all 28 predictions per issue for ordering and diagnostics. Freeze matched scores, eligibility and choices at the close of 11 January 2016. Keep method IDs fixed across all 12 test origins. Update the forecasts weekly.

**Unrestricted selection (primary, RQ2).** For each panel, use daily review and the default economics in Section 7. Rank applicable methods separately by lowest mean absolute scaled error (MASE) across series and lowest mean simulated cost per item-store, without screening for service. Use unrounded scores, breaking ties by a predeclared simplicity order then name. Report matched test MASE, achieved unit fill and mean 84-day cost per item-store. Report test cost of the accuracy choice minus test cost of the cost choice, in normalized units and as a percentage of the latter when positive. Allow negative differences. A winner identified on test data is descriptive only.

**Secondary portfolio constraint.** For each panel and policy, pool fulfilled units across item-stores and matched validation days and divide by pooled requested units for each method. Rank by MASE and cost over the **same** set attaining at least 95% pooled fill. Repeat at 90% and 99% independently of the nominal safety input. Report eligible IDs and counts. If none qualify, report infeasibility and omit the constrained contrast. If only one qualifies, record forced agreement separately from ties and genuine choices. Undefined fill cannot qualify. Zero-demand series contribute no units to either sum but retain their costs; zero pooled demand makes fill undefined. For all panel rankings, including the unrestricted comparison, flag undefined ranking scores and use common scorable methods for both rules. If none remain, report the contrast as undefined. Repeat unrestricted and constrained selection with only the ten shared methods.

**RQ3 review comparison.** First replay each daily choice unchanged under weekly ordering with identical forecast files, demand and opening state, even if it misses the weekly floor. Then reselect on matched validation data under weekly review, recomputing any eligibility and cost ranking. Compare the reselected and fixed methods under weekly review separately from the fixed-method schedule contrast. Report both schedules for RQ2 and RQ5. Fixed-choice replay requires no new LLM calls.

**Full-horizon sensitivity.** For each panel, freeze a separate accuracy winner at the close of 1 February using all 4 × 28 overlapping forecast errors (112 rows per series, 49 distinct targets through 1 February). Keep the 11 January eligibility sets, cost choice and tie rule unchanged. Report winner switches and compare subsequent test costs of both accuracy winners against each other and the same cost choice. Never overwrite matched decisions. This check changes both the lead times scored and the sales dates available. It cannot isolate the effect of horizon alone.

**COMB_TOP3 — Simple Top-3 Validation-Cost Forecast Combination** (Wang & Petropoulos 2016; Petropoulos et al. 2019). At the same 11 January 2016 close, rank the identical eligible methods by unrounded matched validation cost, then simplicity and name. Use item-store cost and eligibility for RQ5 and panel mean cost and pooled eligibility for RQ2, each unrestricted and at ≥95% fill. Freeze the first `k = min(3, |eligible|)` IDs and average their 28-day forecasts pointwise with equal weights `1/k` at each origin. Apply the corresponding singleton and infeasibility rules before averaging. The screen applies to constituents, not the resulting combination.

Reconstruct combined forecasts from the 10 already-saved validation origins without extra forecaster training. Calibrate the combination’s own safety buffer from combined forecast errors, not averaged buffers, using the identical Section 7.3 empirical quantile, maturity cutoffs, pools and fallbacks. Keep final calibration separate from selection; never use later outcomes to revise membership. Simulate a new inventory path rather than averaging costs.

**META_LGBM — Lightweight Non-LLM Tabular Meta-Selector** (Ono et al. 2026; Ulrich et al. 2022). For RQ5 fit one shallow LightGBM cost regressor per panel × schedule (seed 42) using only validation history through 11 January 2016. Reuse the four matched weeks and saved simulations; add no forecast origins. Section 3.1 defines the rolling rows and decision rule.

### 3.1 Decision LLM protocol for SKU-level model selection (RQ5)

#### 1. Define the decision

For each dataset separately, compare each Decision LLM first with the same item-store’s lowest validation cost among methods attaining at least 95% item-store unit fill. Use daily review at L = 7, H = 1, P = 5 and nominal safety of 95%. Repeat without the fill screen and run both regimes with weekly ordering. Record one method per rule for each panel × SKU × store × schedule × service regime key (1,000 pairs × 2 schedules × 2 regimes = 4,000 keys). Compute the deterministic baselines once per key. Each checkpoint makes one independent assignment per key, fixed across all 12 origins. Never pool votes or use one arm’s output in another.

**Best** means the eligible method expected to minimize holding costs plus lost-sale penalties over the next 84 scored days under the specified policy. A single expensive week may obscure otherwise consistently low costs. Whether discounting it helps or hides recurring shortage risk is an empirical question. The forecasting models produce demand estimates. The simulator computes costs, fill rates and orders. Each Decision LLM returns one method ID with evidence codes. Only the held-out replay can tell us whether the choice worked.

#### 2. Freeze inference before validation

Run all three frozen local selectors in text mode using Q4_K_M GGUF weights and one pinned llama.cpp CUDA `llama-server` build. Run one persistent checkpoint at a time (`--parallel 1`; `--flash-attn on` only where supported and verified in the pilot). Keep weights resident between calls, never conversation or prompt state. The published file sizes exclude memory for context, workspace and runtime overhead.

| ID | Model and linked Q4_K_M weight file | File size |
|---|---|---:|
| G | [IBM Granite 4.0 H-1B](https://huggingface.co/ibm-granite/granite-4.0-h-1b-GGUF/blob/main/granite-4.0-h-1b-Q4_K_M.gguf) | 901 MB |
| Q | [Qwen3.5-2B](https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/blob/main/Qwen3.5-2B-Q4_K_M.gguf) | 1.28 GB |
| S | [SmolLM3-3B](https://huggingface.co/unsloth/SmolLM3-3B-GGUF/blob/main/SmolLM3-3B-Q4_K_M.gguf) | 1.92 GB |

**Reproducible model files.** The three repository pages above listed these SHA-256 values on 29 December 2026. Record the immutable repository revisions and verify the downloaded files against these values before the pilot. If a file differs, resolve the version change before running it.

```text
G  da3d737121a96f3c9a316685212376257a7f167b74380855666dd488d6af3bcb
Q  aaf42c8b7c3cab2bf3d69c355048d4a0ee9973d48f16c731c0520ee914699223
S  4de907d2d388a5508fb7cb443a06effe14cce3518b0a78d3bdd9e74d9edce989
```

The pilot in Section 9.3 tests whether each model can run on the laptop. Give all three the same standing regardless of pilot choices. Lock each revision, weight hash, native tokenizer and chat template, hardware, runtime settings, context and output limits, timeout and decoding before validation. Use greedy decoding, sampling off, seed 42, thinking disabled at the chat-template level and the same GBNF JSON grammar for every model. Send byte-identical canonical evidence and user instruction for each key. Only native templating and tokenization may alter input rendering. Never change aliases, row order, eligibility or rules by arm. Start every call with empty context. No truncation, retrieval or shared state. Local fine-tuning is future work only. Do not prepare a fine-tuning dataset.

#### 3. Build a common evidence record

Require complete Section 4 sales history from 1 January 2013 through the close of 11 January 2016. Use only that history, the frozen policy and matched validation outputs derived from them. Run Section 7 continuously across the four matched weeks, without weekly resets. Summarize each issue’s first seven errors against the same days as the inventory charges. Exclude later actuals, final buffers, full-path scores, test rankings, V1 outcomes and model reputations.

| Input | Computation for one decision |
|---|---|
| Policy | R, L, protection days L + R, H, P, nominal safety and item floor or null |
| Demand | For the matched 28 days, daily mean, population standard deviation, zero share and four chronological weekly totals. Report change in mean versus the preceding 28 days and week 4 minus week 1 demand. |
| Candidate by week | Holding and shortage charges, total cost, lost units, fulfilled units, fill, mean signed error (forecast minus sales), MASE using Section 8 and flags for failed fit, non-convergence, Naive substitution and buffer fallback |
| Candidate summary | Sum charges and units, recompute fill from sums, report 28-day bias and MASE, count flagged weeks and show median, maximum and range of weekly costs as indicators of instability, not confidence bounds |

Serialize lossless compact columnar JSON. Put a shared legend first in each canonical record, defining deterministic keys once: `wk` week, `hc` holding charge, `sc` shortage charge, `tc` total cost, `lu` lost units, `fu` fulfilled units, `fill` unit fill, `bias` mean signed error, `mase` MASE and `fl` reliability flags. Use aligned arrays in alias then chronological week order, sorting field names within blocks rather than repeating verbose names across up to 52 rows. Preserve every finite number unrounded, all flags and exact null positions with reason codes. Verify a lossless round trip against the eligible evidence table. Include a numeric tie priority based on the registered order. Mask panel, SKU, store and method identities. Before validation, use a seeded permutation (42) of applicable register entries per panel to assign `C01`, `C02`, … and freeze the private mapping and ascending alias order across keys. Send only eligible rows and generic status flags. Keep model names out of the prompt. Archive the complete table outside the prompt.

#### 4. Apply deterministic rules outside the LLM

Start with the 13 methods available for M5 or the 11 available for Store Item Demand (Section 5). Keep labeled Naive substitutions under the original ID and include the failure flags in the evidence. Distinguish these forecast failures from selector failures. Stop for repair before locking decisions if histories or required simulation rows remain incomplete after forecast fallback. Never impute missing cost or sales as zero. Compare unrounded values. Resolve simple ranking ties by Section 5 register order as the fixed simplicity order, then method name.

- **Unrestricted selection** admits all applicable methods. **Constrained selection** requires positive requested units and fulfilled units of at least 0.95 times requested units over the 28 days. Equality passes. Zero-demand weeks have undefined fill but retain costs and contribute zero units. Never substitute the pooled screen.
- On the identical eligible set, minimize total validation cost or MASE separately. If the training scale is zero, mark MASE undefined and flag the accuracy rule’s minimum-cost fallback. As a deterministic stability diagnostic, minimize the median of the four weekly costs (mean of the middle two), then total cost, then the common tie rule. This tests whether simple resistance to an unusual week suffices, with no new forecast fits.
- With one eligible ID, assign it to every rule without inference and record a forced choice. It qualifies for the service comparison.
- With no eligible ID in the constrained regime, skip inference and flag infeasibility for every rule. Use the method with the highest defined item fill, then lowest cost and the common tie rule. If all fills are undefined, including when total demand is zero, use the unrestricted panel cost choice for that schedule. These fallback assignments remain in the full evaluation and do not count as eligible. A missing required panel choice blocks the run.

**Descriptive rules.** For COMB_TOP3 store the ordered constituent IDs and weights instead of a single ID; verify every component path at all 12 origins. For META_LGBM use exactly the numerical evidence in subsection 3, including demand summaries and each candidate’s weekly costs, bias, MASE, lost and fulfilled units, fill, reliability flags and summaries. Exclude identities and later eligibility. Build one row per item-store and applicable candidate for each prefix: W1–W2 → W3 cost and W1–W3 → W4 cost. Recompute all features as of the prefix close, including demand changes and aggregates; align observed weeks to fixed columns and mark unseen weeks missing. Never use target-week information in features or training-row selection.

At 11 January score each eligible candidate using its full W1–W4 vector. Select the minimum predicted next-week cost with the common tie rule. Both comparators use the same eligible sets, singleton assignments and infeasibility fallbacks above, without LLM calls.

#### 5. Request one selection from each model when two or more methods qualify

Send each request to the resident server with `cache_prompt: false`, an empty context and only the current templated input. Checkpoint every call, including failures, following subsection 7.

The simulator assigns evidence codes by comparing eligible candidates. Award the relevant code to every tied method. Skip undefined metrics.

| Code | Evidence in the candidate’s validation record |
|---|---|
| `TOTAL`, `MEDIAN`, `PEAK` | Lowest total, lowest median or lowest maximum weekly cost, respectively |
| `LOSS`, `BIAS`, `RELIABLE` | Fewest lost units, smallest absolute 28-day bias or fewest weeks with a flagged problem, respectively |
| `W1` through `W4` | Lowest cost in that particular week |
| `ABOVE_MIN` | No other code applies and total cost exceeds the minimum |

Include the code definitions in the record. Use this instruction with the masked, eligible rows and shared context in place of `{record}`.

```text
Choose the listed ID you expect to minimize holding cost plus lost-sale penalties over 84 days.
Start with the lowest total cost. Check whether a single week explains the ranking.
Consider demand changes, losses, bias, weekly cost stability and reliability.
If the evidence gives no reason to switch, keep the lowest-cost candidate.
For an exact tie prefer the smaller numeric tie priority.
All listed IDs are eligible. Use only the record. Return JSON only with keys id and evidence.
Give one ID and one or two distinct codes attached to its row. No explanation.
{record}
```

An example response for Store A below is `{"id":"C02","evidence":["MEDIAN","LOSS"]}`. Require exactly one JSON object with unique keys, one eligible string ID and an array of one or two distinct valid strings for that row. Reject extra text, invented codes and extra fields. For an individual timeout, missing response, invalid JSON, failed schema or ineligible ID, record the reason and use the eligible minimum-cost rule. No retries, voting or manual overrides. Codes audit the cited data, not internal reasoning.

#### 6. Follow the same SKU through two stores

This hypothetical example traces a single selector. Repeat the decision independently for G, Q and S and retain all three answers even when they disagree. The example uses three candidate forecasters, daily ordering and the 95% requirement. For readability, the analyst’s key maps `C01` to Moving Average, `C02` to LightGBM and `C03` to LSTM. The selector sees only eligible aliases. The same SKU has 100 requested units at each store over four weeks. With a penalty of 5 per lost unit, holding cost equals total cost minus five times lost units.

| Store | Alias | Weekly costs | Total | Lost units | Fill | Eligible | Illustrative LLM pick |
|---|---|---|---:|---:|---:|---|---|
| A | C01 | 10, 10, 10, 10 | 40 | 4 | 96% | Yes | No |
| A | C02 | 6, 6, 6, 25 | 43 | 3 | 97% | Yes | Yes |
| A | C03 | 5, 5, 11, 11 | 32 | 6 | 94% | No | No |
| B | C01 | 9, 9, 9, 9 | 36 | 2 | 98% | Yes | Yes |
| B | C02 | 12, 12, 12, 12 | 48 | 4 | 96% | Yes | No |
| B | C03 | 10, 11, 12, 13 | 46 | 5 | 95% | Yes | No |

**Store A.** The simulator excludes LSTM because it fills only 94%. Moving Average costs 40 and LightGBM costs 43. The illustrative LLM picks LightGBM because it lost fewer units and its median weekly cost was 6 versus 10. The expensive fourth week could recur. This choice matches the median rule and may still lose on test data.

**Store B.** LSTM qualifies at exactly 95%. The illustrative LLM and both cost rules select Moving Average, which has the lowest total and median cost. With no service requirement, Store A would also consider LSTM. The unrestricted run uses a separate decision record.

**Execution.** Decode each alias once. Use LightGBM for Store A and Moving Average for Store B at all 12 Tuesday origins in the example’s constrained run. At each origin load that method’s freshly issued 28-day path, operate for seven days and carry stock and pipeline forward. Replay each comparator from identical opening state on identical demand. Never reselect during the 84 days. If a test fit fails, use the registered Naive forecast fallback for that issue and retain the locked selection.

#### 7. Lock and audit the decisions

Before testing, seal one checksummed ledger per checkpoint linked to the shared baseline and canonical input hashes. Record keys, cutoff, evidence, eligibility, mappings, rule choices, rendered prompts, inference configuration, raw outputs, parsed codes, exceptions, final IDs, token counts, elapsed time and peak RAM and VRAM. Index each assignment by run ID, checkpoint hash and shared decision key. Persist dispatch before calling. On restart reuse completed records and treat an interrupted dispatch without output as missing. Rebuild decisions offline from saved inputs and responses without calling again. Verify each selected ID joins exactly one path per test origin.

Retain RQ2 panel MASE and cost choices as context. Compare unrestricted simple item and panel rules with matching objectives to isolate granularity. Constrained panel comparisons also change the service screen and cannot identify an LLM effect.

## 4. Data and forecast calendar

### 4.1 Two panels

| Panel | Read-only source files relative to the project root | Population |
|---|---|---|
| Walmart M5 | `02_data/dataset_01_m5/raw/sales_train_evaluation.csv` and `calendar.csv` | Sample 500 of 30,490 item-store series |
| Store Item Demand | `02_data/dataset_02_store_item_demand/raw/train.csv` | Use all 500 store-item pairs |

1. Map M5 day codes to dates. Normalize Store identifiers consistently across every method. Enforce a unique dataset, series and calendar date key.
2. Restrict both panels to 1 January 2013 through 22 May 2016. Check 1,238 dates per series, nonnegative values, duplicates, gaps and missing observations. Investigate gaps before any imputation. Preserve real zero-sales days.
3. Compute M5 selection features using **training dates only**. Keep the V1 department-by-demand-pattern strata. For zero share above 80% use highly intermittent, above 50% through 80% intermittent. For the rest use coefficient of variation below 0.5 for smooth, below 1 for moderate, otherwise variable. Flag all-zero histories separately and document their treatment.
4. Use proportional stratum allocations with deterministic rounding to exactly 500, stable ID order and seed 42. Save the sample, counts and thresholds. Report overlap with V1 and group sizes. Do not generalize from tiny groups.
5. Sales proxy demand. Stockouts can conceal unmet demand, and observed sales cannot identify it. Keep price, promotion, holiday and external signals out of the primary experiment.

### 4.2 Calendar and decision cutoffs

| Period | Inclusive dates | Days | Purpose |
|---|---|---:|---|
| Training | 1 Jan 2013 – 31 Oct 2015 | 1,034 | Sample definition, inner tuning, scaling reference |
| Validation | 1 Nov 2015 – 1 Feb 2016 | 93 | Historical error calibration and pre-test choices |
| Test allocation | 2 Feb – 22 May 2016 | 111 | Twelve expanding-window forecasts and inventory replay |

A **forecast origin** is the first predicted day. At origin t, only observations strictly before t may be used. The horizon is how far ahead the forecast reaches. Increasing origins adds fits. Scoring shorter prefixes adds no fits.

- **Validation origins.** Ten Tuesdays from 3 November 2015 to 5 January 2016 inclusive. The first six issues supply residuals for calibration and do not enter selection scores. Use the last four as specified in Section 3. Actuals from 12 January through 1 February may inform final safety calibration, test warm-up and the separate overlapping-score sensitivity, never matched choices.
- **Matched validation dates.** Each issue contributes one week of error, cost and service observations. The four weeks run from 15–21 December, 22–28 December, 29 December–4 January and 5–11 January. The simulator may use predictions beyond a scoring week to size orders. It may never use later actual sales to make an earlier decision.
- **Test origins.** 2, 9, 16 and 23 February, 1, 8, 15, 22 and 29 March, and 5, 12 and 19 April 2016. All twelve are Tuesdays. The first four dates extend V1 backward. Recompute every method under the V2 protocol.
- **Forecast scoring.** Match the first seven targets of each issue to the 84 operating dates below. Report 14- and 28-day cumulative-prefix scores separately as diagnostics. Twelve overlapping full paths cover 105 distinct dates through 16 May. Six later dates in the common file remain unused.
- **Inventory scoring.** Use the first seven operating days starting on each issue date, carrying stock and deliveries forward. This produces 84 distinct operating days from 2 February through 25 April. Longer forecast steps remain available for ordering.
- **Historical comparison.** Report a separately labeled V2 subset for the eight original test origins from 1 March through 19 April. V2 sample membership, calibration and simulation differ. Avoid attributing all changes to the new methods.

**Why move the boundary?** M5 sales stop on 22 May at day 1,941. Later dates in the calendar do not supply sales. Twelve complete weekly forecasts need 105 dates, while the original test allocation offers 83. Moving the start back four weeks preserves weekly spacing and the original eight origins. Those February dates were part of V1 validation, so discard V1-selected parameters and tune afresh. Treat the study as a retrospective reanalysis of previously explored datasets.

**Holiday regime.** The matched window (15 December 2015–11 January 2016) spans major US retail holidays, including Christmas store closures on M5. Diagnose holiday-to-spring transfer by comparing validation and test cost and fill, and report per-item-store 95% fill infeasibility rates by panel and schedule.

## 5. Model register and fitting rules

Keep the original applicability of the specialist models. The 14 distinct methods give **13 methods on M5 and 11 on Store**, or 24 model-dataset combinations. Compare the ten shared methods across panels. Show specialists within their own panel.

| # | Method | M5 | Store | Implementation and saved state |
|---:|---|:---:|:---:|---|
| 1 | Naive | Yes | Yes | Last observed sale, timestamp and rule |
| 2 | Seasonal Naive | Yes | Yes | Last seven observations and weekday alignment |
| 3 | Moving Average | Yes | Yes | Choose a 7-, 14- or 28-day window. Save the selected length and trailing observations. |
| 4 | Simple exponential smoothing (SES) | Yes | Yes | Smoothing coefficient and final level |
| 5 | Double exponential smoothing (DES) | Yes | Yes | Holt level, trend, coefficients and initialization |
| 6 | Triple exponential smoothing (TES) | Yes | Yes | Additive Holt-Winters level, trend, weekly seasonal state and coefficients |
| 7 | ARIMA | Yes | Yes | Retain the V1 (1,1,0) specification. Save fitted parameters, differencing and prediction state. |
| 8 | SARIMA | No | Yes | Retain (1,1,0) with seasonal (0,1,1,7). Save fitted state and diagnostics. |
| 9 | Croston | Yes | No | Nonzero size, interarrival estimate, counter and smoothing parameter |
| 10 | Syntetos-Boylan approximation (SBA) | Yes | No | Croston state plus correction formula and parameter |
| 11 | Teunter-Syntetos-Babai (TSB) | Yes | No | Size, occurrence probability and both smoothing parameters |
| 12 | Global LSTM | Yes | Yes | One pooled model per panel and origin. Save weights, architecture and per-series scaling. |
| 13 | **LightGBM** | Yes | Yes | Global boosted trees, native model file, feature schema and historical lag state |
| 14 | **XGBoost** | Yes | Yes | Same supervised task as LightGBM, native model file, feature schema and historical lag state |

### 5.1 Fair comparison

- Use the same origin dates, series, actuals and forecast lengths for every eligible method. Local models see one series. Global models pool series only within the same panel. Disclose this difference.
- Refit or update at each origin using only available history. Freeze the tuning rule, candidate set, transformation, model settings and fallback logic before validation. Recompute history-dependent states as new observations become available.
- Within training, use three disjoint 28-day target blocks ending 5 September, 3 October and 31 October 2015 for limited tuning. Expand the training prefix before each block. Use the same validation objective, mean series MASE, for candidate selection. Log scores, resource cost and the tie break. Keep fixed specifications labeled as fixed.
- Use the original small smoothing, moving-average and intermittent-demand grids as starting candidates. Do not copy final V1 validation winners. Keep the tree search small and equal across libraries. For stochastic fits use seed 42, and record thread counts and library versions.
- Apply the same nonnegative clipping rule before scoring and simulation. Retain unclipped outputs for diagnostics. Do not round demand forecasts to integers. Keep missing dates distinct from zero sales.
- Log skipped fits, non-convergence, exceptions, invalid predictions and fallback counts by panel and origin. Define a common Naive fallback in advance. Persist its state and label the original failure. Report both the operational results including fallbacks and a matched successful-fit sensitivity check.

### 5.2 LSTM

Retain a 28-day input, a direct 28-output head, one recurrent layer with 32 hidden units, batch size 256, mean squared loss, up to five epochs and patience two. Reduce the batch size if the pilot requires it and record the change.

For each inner fold, split by **target date** before generating windows. No training target may overlap a validation target. Fit each scaler on the fitting prefix alone. Use inner validation to choose a fixed epoch count, then refit on the available prefix at each research origin. Build windows lazily in batches. Record the scaler for constant histories and test inversion to sales units.

### 5.3 LightGBM and XGBoost

Train one pooled, one-day-ahead regressor per library, panel and origin. Forecast 28 days recursively, appending predictions to temporary history. Never insert actual sales within that forecast path. This avoids fitting 28 separate models for each algorithm. Document the difference from the direct LSTM.

| Feature group | Proposed inputs |
|---|---|
| Lags | 1, 7, 14, 21 and 28 days |
| Rolling demand | Mean, standard deviation and zero fraction over 7, 14 and 28 completed days |
| Demand occurrence | Days since last positive sale, with an indicator if none exists |
| Weekly position | Weekday derived from the forecast date, consistent with weekly seasonality in the other methods |

Shift demand before rolling calculations. Build all features from an identical function for training and inference. Drop early rows without sufficient lag history using a fixed rule. Use float32 arrays and deterministic column order. Exclude product IDs and external covariates from the primary feature set.

Start with squared-error regression, learning rate 0.05 and shallow trees. Compare at most two depth settings, for example 4 and 6, with a cap of 200 boosting rounds. Choose rounds using chronological validation and compare candidates on full recursive paths. Record leaf limits, regularization, seeds and effective training rows. Finalize settings after the feasibility pilot and before test evaluation.

## 6. Permanent model storage and reuse

**Required outcome.** In a fresh Python process, load any saved research fit and reproduce its forecast without retraining or reading future sales. A CSV of predictions alone does not satisfy this requirement.

### 6.1 Artifact structure

Use `models/<run_id>/<stage>/<dataset>/<method>/<origin>/<fit_id>/`. Stages are inner tuning, calibration, evaluation and final refit. Include fold, parameter-set ID and seed in the fit ID. Store local fits in indexed per-origin bundles keyed by series ID to avoid thousands of small files.

| Artifact | Required contents |
|---|---|
| Model or rule | PyTorch state dictionary with architecture, native tree files, restorable statistical fitted states, or exact baseline rule and sufficient state |
| Preprocessing | Scalers, feature order, lag history, seasonal position, transforms, missing-value and clipping rules |
| Metadata | Run ID, dataset, sample hash, training dates, cutoff, horizon, parameters, seed, code hash, dependency versions and input schema |
| Diagnostics | Fit status, convergence, fallback reason, time, peak memory, model size and validation scores where applicable |
| Verification | Input example, expected 28 values, reload error, file hashes and validation status |

- Save each completed fit, including tuning candidates, before marking its task complete. Write to a temporary path, verify, then finalize. Store every evaluated series even when its method reduces to a simple rule.
- Save fitted statistical parameters **and** sufficient filter state or reconstruction history. A list of ARIMA orders does not reproduce a fitted forecast. For local state-space fits, especially the 33,000 ARIMA/SARIMA fit attempts, store compact fitted parameters and minimal Kalman filter end-state or sufficient reconstruction state in compressed per-origin indexed bundles. Never pickle full statsmodels results objects. In a fresh Python process verify maximum absolute forecast replay error `< 1e-5` across all 28 values for each saved fit. Load serialized Python objects only from trusted local runs.
- Maintain a machine-readable registry with artifact paths, stage, panel, method, series coverage, issue date, cutoff, status and checksum. Store the calibrated inventory buffers separately with their own cutoff.
- Reload and compare each fit's prediction with the saved original using predeclared numerical tolerances. Start with absolute and relative tolerance of 0.00001 for floating-point predictions and exact equality for IDs and dates. Investigate every failure.
- Provide a local inference function accepting an artifact ID, dated series history and a requested horizon up to 28 days. Validate frequency, history length, series identity, date order and features. Clearly separate replay of an old forecast from updating a model to a new cutoff.
- After evaluation is locked, create a separately labeled final-fit bundle for each applicable method using the full common history. Never use final-fit predictions for test scores. New products or datasets require independent validation and may require refitting. Local fitted states are specific to their item-store series.

## 7. Inventory experiment

### 7.1 Two review schedules

Use one tested order-up-to simulator with two review schedules. Forecasts are refreshed weekly in both. This isolates the effect of how often the retailer can act.

| Setting | Daily review | Weekly review |
|---|---|---|
| Review interval R | 1 day | 7 days, on issue day |
| Lead time L | 3, 7, 14 days | Same |
| Nominal safety setting | 90%, 95%, 99% | Same |
| Holding cost H | 1 per unit per day | Same |
| Lost-sale penalty P | 3, 5, 10 per unit | Same |
| Default comparison | L = 7, 95%, H = 1, P = 5 | Same |
| Scenarios | 27 | 27 |

The primary RQ2 and RQ5 comparisons use V1’s daily ordering convention. Both schedules use deterministic lead times, lost sales, fractional quantities, no fixed order fee and no capacity limits. This is a comparison of two review intervals in the same policy family. The 54 settings do not represent 54 independent experiments.

### 7.2 Daily event sequence

1. Receive orders due at the start of the day. Load the latest weekly forecast if a new one is due.
2. On review days, set the protection period to L + R days, including today. Sum the matching days from the latest forecast and add the calibrated buffer. Check coverage explicitly. Never silently fill a missing forecast tail with zero.
3. Inventory position equals on-hand units plus outstanding deliveries. Order the positive difference between the target and position. Schedule arrival exactly L days later.
4. Observe today's sales proxy only after the ordering decision. Fulfil from on-hand stock. Record unmet units as lost sales without backorders.
5. Charge H on end-of-day units and P on lost units. Carry both stock and open orders to the next day, including across forecast origins. Track physical units separately from monetary costs.

**Initialization.** For each series and lead time, start a common 28-day warm-up on 5 January 2016 with a trailing-average demand estimate and empty pipeline. Use a shared historical rule throughout warm-up, ordering daily up to the trailing 28-day mean times (L + 1). Save the state immediately before 2 February. Use the same opening stock and pipeline across methods within each policy setting. For the primary daily versus weekly comparison, use the same daily-rule warm-up state for both schedules at a given series and lead time. Use schedule-specific warm-ups only as a sensitivity check. Exclude warm-up costs. Initialize the validation replay by the same rule over 17 November–14 December 2015, using only earlier history at each decision.

**Scoring boundary.** Stop charging after 11 January for validation and 25 April for testing. Use forecasts beyond each cutoff for valid decisions near the end. Record terminal stock and outstanding orders. Report a sensitivity check excluding the first and last 14 scored test days. Do not add a terminal penalty after inspecting results.

### 7.3 Safety stock without future information

V1 used the realized errors of the window being simulated. Replace that calculation for every V2 method.

- For each historical review, calculate cumulative actual minus predicted demand over the complete protection period. Match model, dataset, lead time, review interval and forecast age. At a decision date, use only errors whose entire protection period has already ended.
- Normalize errors using a pre-issue demand scale, for example the trailing 28-day mean floored at one unit. Pool historical errors within training-defined demand groups to support sparse series. Pool Store across its panel. Document pool sizes and coverage.
- Estimate the requested empirical quantile of normalized cumulative error. Multiply by the current historical scale and floor the buffer at zero. Fix the quantile convention in configuration. For a group with fewer than 100 matured errors or fewer than three distinct historical issues, fall back to panel-level errors at the same settings. If no usable pool exists, use a prespecified historical seasonal-naive error buffer and flag it.
- For matched validation, update buffers only with errors matured before each decision. Never backfill the four operating blocks with final calibration estimates or charge additional days to score longer forecast paths.
- Freeze the final validation-derived buffer lookup before 2 February. During testing, allow the trailing scale to reflect observed history. Keep buffer quantiles fixed. Treat the 99% estimates as exploratory when the history is thin.
- Report nominal settings separately from realized daily service, cycle service and unit fill rate. A nominal 95% input is not a guarantee of any one achieved service measure.

### 7.4 Inventory outputs

For each panel, series, model and policy setting, save holding cost, shortage cost, total cost, lost units, stockout days, mean physical inventory, order count, order volume, opening and terminal state, and fill rate. Retain daily traces for the two default settings and deterministic diagnostic examples. Aggregate other scenarios as they run to conserve disk.

- **Total cost** = H × sum of daily closing stock + P × sum of lost units.
- **Daily service** = fraction of scored days with no shortage.
- **Unit fill rate** = fulfilled units divided by requested units. Flag a zero denominator as undefined, not a pass or miss. Report pooled fill alongside per-product (item-store) fill, counts and shares below each applicable floor among pairs with positive demand, percentage-point shortfalls, lost units and holding and shortage costs in validation and test. A pooled pass need not protect each product.
- **Cycle service** = fraction of complete review cycles without a shortage. Document the cycle boundary.
- Report costs as normalized units per series over 28 validation or 84 test days and per series-day. Do not compare an 84-day total directly with V1's mean 28-day window cost.

## 8. Evaluation and statistical evidence

### Forecast metrics

Use one scoring module on the same prediction rows for every family. Retain MAE, RMSE, sMAPE, WAPE, MASE and RMSSE. Add signed bias, defined as forecast minus actual, as a diagnostic. Negative bias indicates underprediction.

| Metric | Calculation |
|---|---|
| MAE | Mean absolute daily error over all eligible rows |
| RMSE | Square root of the mean squared error over all rows. Do not average window RMSEs. |
| WAPE | Sum of absolute errors divided by sum of actual units across all rows, expressed as a percentage |
| sMAPE | Mean of 200 times absolute error divided by the sum of absolute actual and predicted values. Exclude and count zero-zero pairs. |
| MASE | Per-series mean absolute error divided by mean absolute seven-day differences in the fixed training period, then average across series |
| RMSSE | Per-series square root of mean squared error divided by mean squared seven-day differences, with the entire ratio inside the square root, then average across series |

For a zero denominator report the score as undefined and publish its count. Never silently add a small constant. Use identical eligible series for paired comparisons. Separate pooled demand-weighted results from equal-series averages.

### Core contrasts and reporting populations

**RQ5 first.** For each checkpoint within each dataset, pair each item-store’s 84-day test cost under the minimum validation cost rule with its cost under that Decision LLM. Use daily review, L = 7, nominal safety 95%, H = 1, P = 5 and the 95% item-store validation fill floor. Average **baseline minus LLM** equally over all 500 pairs, including forced choices, infeasible cases and failures. Positive favors the LLM. Report zero and negative estimates equally, plus the difference as a percentage of mean baseline cost when that denominator is positive. Repeat descriptively for feasible keys and for keys with at least two eligible methods, retaining response failures in that subset. Report counts, agreement and switches, failures by reason, fallback shares, call counts, total and median inference time and peak memory.

Use the same cost sign for comparisons against the item MASE and median-cost selectors and for unrestricted and weekly analyses. Show achieved pooled and item fill, changes in percentage points (LLM minus comparator), 95% misses and shortfalls among positive-demand pairs, lost units and both cost components alongside each cost contrast. Treat 95% as a reporting reference only for unrestricted choices. Report lower cost with worse service as a trade-off. No noninferiority margin is assumed. A nonsignificant service difference cannot establish equivalent service. Keep the unrestricted RQ2 accuracy-minus-cost contrast separate, including when its choices coincide.

**What explains the difference?** For each store and SKU, show the selected method, the minimum-cost rule’s method, whether the two differ, and the paired test difference. Split the overall mean cost difference into contributions from agreements and switches, each divided by the full panel size. Agreements must contribute zero under the same replay. Report how often each LLM agrees with the median rule when it rejects the lowest total cost. This distinguishes simple weekly stability from other selection patterns without claiming that evidence codes reveal the model’s reasoning.

**Direct comparisons (secondary).** On the same daily default, 95% screen, 500 pairs and 84 days per panel, compare G vs Q, G vs S and Q vs S. For A vs B use cost B minus A and fill A minus B, so positive favors A. Include all assigned fallbacks. Report paired cost components, lost units and fill gaps alongside method agreement, three-way unanimity and the contribution of disagreements to mean cost. Separate forced and fallback agreement from genuine choices. On common multi-candidate keys, compare failure rates by reason and show agreement among jointly valid answers. Report weekly-cost stability of selected methods, switches under weekly reselection and pilot repeat and order sensitivity separately. Compare latency and memory alongside decision quality.

**Uncertainty and multiplicity.** Use the paired bootstrap below for both sets of tests, resampling the same series indices across models and rules within each dataset. Recompute pooled fill from sums in each draw. Report pointwise 95% intervals for paired costs and fill differences, flagging undefined denominators. Test zero mean cost difference with two-sided paired bootstrap tests. Center replicate means on the observed mean and count absolute deviations at least as large as the absolute observed mean. Add one to count and denominator. Apply the Holm correction at 0.05 separately within each family of tests.

- **Eight primary tests** include six RQ5 baseline contrasts (three checkpoints × two panels) plus two unrestricted RQ2 accuracy-minus-cost contrasts (one per panel).
- **Six secondary tests** cover the three direct LLM pairs on each of the two panels.

Report degenerate contrasts descriptively without significance claims. If a model or panel is incomplete, mark its contrasts as non-estimable. Keep both types of slots at p = 1 for adjustment only. Do not shrink either family. Treat service, diagnostics, subsets and remaining RQ5 comparisons as descriptive.

**Descriptive comparisons only.** Report cost and service for COMB_TOP3 at item-store (RQ5) and panel (RQ2) levels and META_LGBM at item-store level (RQ5). Both are outside the 8-slot primary and 6-slot secondary Holm families. Multiplicity control is unchanged.

### Statistical checks

1. Predeclare the main comparisons from Section 3 before test scores are generated. Report cost, fill rate and forecast accuracy together. Include absolute and relative differences and the fraction of series each method wins.
2. Preserve pairing by dataset, series, origin and target date. Assert that actual sales agree before comparing errors. For cost, compare the same series over the same continuous operating dates.
3. Collapse repeated observations to paired per-series outcomes for the main uncertainty analysis. Draw 5,000 paired bootstrap samples with seed 42 for 95% percentile intervals. Preserve M5 strata in resampling. For Store, interpret intervals as sensitivity to series composition because the full panel is observed.
4. Report sensitivity to common shocks using contiguous calendar blocks shared across series and leave-one-store-out summaries. Resample daily cost differences from the completed simulations without resetting inventory at block boundaries. Acknowledge the short evaluation period and the limited number of independent blocks.
5. For other prespecified paired tests outside these two families, use a series-level signed-rank comparison where appropriate, report effect sizes and correct within declared comparison families using a tested Holm implementation. Do not describe an ordinary paired t statistic as a Diebold-Mariano test.
6. Report the default rankings, frequency of policy wins, cost versus service curves, and sensitivity to lead time and penalty. Count ties using unrounded costs. Interpret grid wins as conditional counts, not probabilities of future success.
7. Omit each matched validation week in turn from score aggregation only. Recompute MASE, cost, pooled fill, eligibility and panel rankings on the other 21 days. Report switches and infeasibility without replacing frozen choices. Keep all stock transitions, orders, deliveries and calibration history intact, including the omitted week.
8. For full-path diagnostics, run a nonoverlapping forecast check on origins 1, 5 and 9. Compare against the original eight-origin date subset. Report the limits of one main training seed and shared retail demand shocks.

## 9. Laptop workload and controls

### 9.1 Work estimate

Figures below assume all planned methods and all 500 series per panel. They exclude tuning candidates, warm-up and final refits unless explicitly stated.

| Work item | Calculation | Expected size |
|---|---|---:|
| Distinct daily series | 2 × 500 | 1,000 |
| Eligible model-panel pairs | 13 + 11 | 24 |
| Predictions per pair for testing | 500 × 12 × 28 | 168,000 |
| Test forecast rows | 24 × 500 × 12 × 28 | 4,032,000 |
| Validation forecast rows | 24 × 500 × 10 × 28 | 3,360,000 |
| Matched validation rows within those forecasts | 24 × 500 × 4 × 7 | 336,000 |
| Matched test rows within test forecasts | 24 × 500 × 12 × 7 | 1,008,000 |
| Global model fits across validation and test | 3 × 2 × 22 | 132 |
| ARIMA and SARIMA local fit attempts | 3 model-panel pairs × 500 × 22 | 33,000 |
| Policy summaries by method and panel | 24 × 54 | 1,296 |
| Continuous test paths across all settings | 24 × 500 × 54 | 648,000 |
| Scored series-days across the grid | 648,000 × 84 | 54,432,000 |
| Common RQ5 keys | 1,000 × 2 schedules × 2 regimes | 4,000 |
| Maximum LLM assignments | 4,000 × 3 checkpoints | 12,000 |

Count actual dispatches separately from assignments. Call once per checkpoint only on keys with at least two eligible IDs, at most 12,000 calls excluding the pilot. Budget for three ledgers and one shared baseline table. Neither the 12 origins nor fixed-choice replays multiply calls. All selectors reuse saved forecast and inventory paths. These counts measure workload. All three models see the same underlying cases. For fixed forecasts and buffers, changing P changes cost accounting only. Simulate the 18 distinct combinations of review interval, lead time and safety setting once per model and series, then price each path at three penalties. This reduces state updates from 54.43 million to 18.14 million before additional checks.

### 9.2 Execution rules

- Start with one training process and two CPU threads. Benchmark two versus four threads on a small run. Avoid nested parallelism. Record available RAM, disk space, CPU and package versions before scaling.
- Use a pilot with 25 series per panel, two historical origins and all 14 methods across their applicable panels. Choose pilot dates inside training. Exercise both review schedules and a full policy grid on a small sample. Run the separate selector pilot below. Pilot outputs are for engineering checks only.
- Measure elapsed time, peak memory, fitting failures and serialized bytes per method. A V1 log recorded about 40 minutes for 4,000 SARIMA fits. Use this only as a reference. Estimate V2 time from the pilot, including reload verification.
- Work one panel and origin at a time. Chunk local fits into groups of 25–50 series. Use compressed columnar forecast partitions and vectorized inventory batches. Release each tree training matrix before starting the next model.
- Cache forecasts by run, panel, origin and method. Reuse predictions for every inventory setting, horizon prefix, diagnostic and plot. Never retrain merely to change a lead time or penalty.
- Track task status as pending, running, verified or failed. Resume from the last verified partition after interruption. Check hashes and row counts before skipping work. Keep failed tasks visible.
- If the forecasting pilot is too heavy, reduce concurrent workers, batch size, tuning candidates or optional diagnostics first. Preserve both core questions, both panels, all 14 methods, saved states and timing safeguards. If resources still fall short, preserve the 12-origin design and record the blocker.

### 9.3 Decision LLM hardware feasibility pilot

**Proposed pilot settings.** Target the MSI GL65 Leopard 9SCXK running Windows 11 with an i5-9300H (4 cores, 8 threads), 8 GiB installed RAM and a GTX 1650 with 4 GiB VRAM. Record the actual hardware and software at run time. Keep pilot artifacts and calls outside the study ledgers. No pilot has run yet. Use the following thresholds as planning assumptions and settle the time and memory budgets before collecting pilot measurements. Do not rank economic performance or deploy a selector.

**Launch guard.** Before any unattended heavy stage and each checkpoint load, require ≥2.0 GiB available host RAM. Pause launch if desktop applications leave less and remeasure before proceeding. This launch threshold is separate from the in-run headroom checks below.

1. **Prepare training-only cases.** Sample 25 pairs per panel with seed 42 across stores, demand levels and zero shares, including intermittent series where present. Derive sampling features, scaling and provisional model settings only from history ending before the first pilot calibration issue. Use historical Tuesday issues on 1, 8, 15 and 22 September 2015, fitting and calibrating only from earlier history. Use the six preceding Tuesdays from 21 July to 25 August for calibration and 4–31 August for warm-up. Use only errors that have matured by each decision. Score four continuous first weeks through 28 September. Build all 200 keys across schedules and regimes. Include the longest unrestricted records per panel under each tokenizer as stress cases with all 13 M5 or 11 Store candidates. Run the union of these stress cases on every checkpoint. Use a stable case ID to break length ties. Keep these pilot-only origins and fits out of the study workload in Section 9.1.
2. **Preflight each load.** Pin and log Windows and driver versions, CUDA, llama.cpp commit, build flags and binary hash, weight revisions and SHA-256 hashes, templates and tokenizers. Stop forecasting jobs, unload the previous model and measure fresh available RAM and free dedicated VRAM. Run strictly sequentially (G → unload → Q → unload → S), one persistent `llama-server` checkpoint and one request at a time. Start with full GPU layer offload, batch 256 and four CPU threads. Verify `--parallel 1`, Section 3.1 decoding, empty-context isolation with `cache_prompt: false` and per-call checkpointing. Enable `--flash-attn on` only after verifying support.
3. **Lock one shared context.** Measure the longest unrestricted compact columnar stress prompts (13 candidates on M5 and 11 on Store) with all three native templates and tokenizers, including instructions and legend. Reserve 64 output tokens. If every worst-case templated input fits within 4,032 tokens (target ≤3,800 for margin), lock `n_ctx = 4,096` with FP16 KV cache for all three arms. Otherwise, if all fit within 8,128 input tokens, lock `n_ctx = 8,192` with q8_0 KV cache (`-ctk q8_0 -ctv q8_0`) for all arms. If neither fits, stop. Recheck every study prompt before dispatch. Any overflow is a hard rejection: record incomplete coverage for the affected model, never truncate or shorten one arm’s evidence.
4. **Pre-pilot compatibility gate.** Before the 200-key pilot, verify on both Qwen3.5-2B and SmolLM3-3B that template-level no-think mode works together with the identical GBNF JSON grammar. Inspect rendered prompts and require schema-valid JSON without reasoning text or tags on fixtures. Block the pilot on failure.
5. **Exercise and measure.** Record cold load time and first-call latency separately using one warm-up request drawn from the stress set. Run all genuine sample calls warm with reset contexts. Repeat each stress case twice unchanged and once with reversed row order, preserving aliases. Measure ID and code agreement with the original. These extra calls are diagnostic only and cannot change study order or decisions. Inject zero-eligible and singleton no-call fixtures, malformed JSON, wrong codes, ineligible IDs, simulated timeout and interruptions before and after response persistence. Verify exact fallbacks, offline replay and no duplicate dispatch. Exclude the warm-up, injected faults and diagnostic repeats from response rates. Give the counts of genuine attempts and valid responses per panel and overall.
6. **Project workload.** Log prompt and output lengths, warm median and 95th percentile (p95) end-to-end latency, peak RAM and VRAM and minimum system headroom through load and inference. Sample Windows available physical memory and GPU free memory every 250 ms and record process peaks where available. Report observed peaks with the sampling interval. For each model, project cold load time plus 4,000 times the larger of first-call and warm p95 latency, including ledger writes. Sum across models. Also show an estimate based on mean warm latency and the observed fraction of cases requiring a call. Label both projections separately from measured timings.

| Check per model | Pass | Conditional | Fail |
|---|---|---|---|
| Minimum available RAM and free dedicated VRAM | At least 1 GiB and 512 MiB respectively | Both at least 512 MiB and 256 MiB respectively but below pass on either | Either below conditional minimum |
| Valid eligible ID with one or two distinct attached codes and exact schema, over genuine sample calls | ≥99% | ≥95% but <99% | <95% or no genuine calls |
| Projected time per arm | ≤24 h (≤72 h total at pass) | >24 to 36 h | >36 h |
| Reliability | All prompts fit, fixtures pass, no OOM, crash or real timeout (120 s per request) | None | Any violation |

**One controlled retry.** Use the worst rating across checks for each model. Stop a run immediately on memory exhaustion or unsafe headroom. For memory or timing shortfalls, allow one fresh pilot run at batch 128. For GPU memory pressure, also offload half the transformer blocks to the GPU (round down), keeping the rest on the CPU only if estimated host memory use leaves at least 512 MiB available. Skip the retry if the host cannot support it. Keep the same weights, full records, context, output cap and scoring rules. Retain both logs and disclose differences in offload when comparing speed. No retry for correctness failures. Use a successful retry’s measurements for the final rating. Otherwise retain the initial rating if that configuration completed safely, or record failure.

**Decision before validation.** Freeze passing configurations. For a conditional result, document the limiting metric and compare it with the predeclared resource budget before proceeding. Three 36-hour projections total 108 hours of sequential inference. Mark failures as infeasible on this setup. Keep every feasible model even if another was faster.

**Incomplete coverage.** A failed, unavailable, incomplete or fallback-only checkpoint is a feasibility finding. Preserve partial logs, mark affected contrasts non-estimable and report surviving models as an incomplete design. If none can run, stop RQ5 and report the pilot findings. Individual invalid answers on a working checkpoint still follow Section 3.1. Never replace an arm or fabricate a full comparison. Freeze all decisions on feasibility before validation. Never use test outcomes to revisit pilot settings, rerun selection or revise results.

## 10. Validation gates

| Gate | Required evidence before proceeding |
|---|---|
| Isolation | A dry run resolves every output under V2. Existing tracked files and frozen evidence are unchanged. |
| Data | 500 unique series per panel, unique daily keys, verified date coverage and training-only M5 selection |
| Timing | Every forecast input predates its origin. Training and validation target dates are disjoint. Changes to future sales cannot change earlier predictions, opening buffers or orders. |
| Calendar | Six calibration-only issues, then four 7-day blocks with 28 unique matched dates versus 49 full-path dates. Twelve complete test paths with 84 matched dates versus 105 full-path dates. Verify unique issue-target keys, prefixes and exact agreement with operating dates. |
| Selection | Changing sales from 12 January onward must leave matched scores, candidate sets, prompts and frozen panel and SKU choices unchanged. Changing test sales must also leave full-horizon choices, the final buffer lookup and opening state unchanged. Verify separate snapshots and unchanged stock traces under week omission. |
| Eligibility | Check pooled versus item fill, exact thresholds, zero demand, undefined scales, ties, singleton, infeasibility and flagged SKU fallbacks. Both rankings see identical candidate IDs within each comparison. |
| Hardware pilot | Verify per-arm measurements, recovery history, feasibility status, environment pins and recorded budgets before validation. |
| Decision LLMs | For a complete run verify 4,000 unique keys per arm and shared rule, 12,000 arm assignments, identical canonical record hashes, aliases, order and eligibility across arms, and separate dispatch and response logs. Reconcile calls with genuine choices only. Test invalid responses, no-call cases and restart. |
| Selector replay | Rebuild IDs, codes and exceptions offline. Check all 12 joins per ID and reproduce 84-day costs and fill from saved paths. Equal IDs must yield identical costs under the same policy. Reconcile component sums, disagreement contributions and contrast signs. |
| Forecast integrity | 4,032,000 expected test rows including labeled fallbacks. Actuals match the raw data. Every invalid forecast and undefined metric is accounted for. |
| Model reuse | Every completed artifact passes checksum, schema and prediction replay in a clean process. A missing checkpoint fails the run audit. |
| Simulation | Hand-calculated examples and scalar versus batch checks agree for zero, constant, intermittent and spike demand. Orders arrive exactly on schedule. |
| Accounting | Opening stock plus receipts equals fulfilled demand plus closing stock. Requested demand equals fulfilled plus lost units. Changing only H or P leaves the physical path unchanged under a fixed policy. |
| Inference | Verify common paired samples, reproducible intervals and separate eight- and six-slot Holm calculations including unavailable contrasts. Never count repeated dates as independent sales realizations. |
| Publication | Every number in the manuscript maps to one run ID, a saved source table and a reproducible calculation. No result is hard-coded as an expected winner. |

## 11. Implementation sequence

| Stage | Work | Completion criterion |
|---|---|---|
| 0. Plan | Protocol v1.0 locked: primary protocol and service screens, eligibility rules and local inference budget. | RQ5 and RQ2 contrasts, populations, multiplicity and laptop budget agreed; ready for Stage 1 implementation |
| 1. Foundations | Set up isolated paths, environment lock, manifests and split generator. | Data and temporal checks pass |
| 2. Pilot | Implement a common fit, forecast, save and reload interface. Run forecast and local LLM feasibility trials within training. | Document time, memory, storage and restart behavior. Record feasibility for all three arms and freeze manifests, aliases, schema, prompt and decoding |
| 3. Forecasting | Port the 12 V1 methods, add both boosted trees, complete inner tuning and build the ten validation issues without joining later actuals. | All eligible method-panel pairs reload correctly |
| 4. Policy validation | Implement historical buffers, event checks and continuous daily and weekly replay through 11 January. Freeze panel COMB_TOP3 membership. | Freeze matched panel choices for both schedules and all screens at 11 January close |
| 4a. SKU selection | Run each feasible RQ5 arm and shared item baselines for both schedules and regimes from the same January snapshot. Fit META_LGBM on rolling validation rows and freeze its picks and item-store COMB_TOP3 membership. | Lock and replay all decisions and exceptions. Verify eligibility, fallbacks and independence from later sales |
| 4b. Final calibration | Complete validation through 1 February (including COMB_TOP3 buffers), test warm-up and separate full-horizon reselection. | Lock buffer lookup, opening states and sensitivity choices. Verify matched snapshots unchanged before testing |
| 5. Evaluation | Run the twelve origins, evaluate all horizons and simulate the policy grid. Join frozen RQ5 and RQ2 choices to paths. | Forecast, coverage and accounting checks pass |
| 6. Analysis | Estimate primary RQ5 and RQ2 effects, secondary LLM pair differences, service trade-offs, robustness and subgroup results. | All tables and plots regenerate from saved outputs |
| 7. Reuse and paper | Build final-fit bundles, test standalone inference and assemble the manuscript. | Independent replay and claim traceability pass |

## 12. Paper and reproducibility deliverables

### Manuscript

Follow the [IJPE Guide for Authors](https://www.sciencedirect.com/journal/international-journal-of-production-economics/publish/guide-for-authors). Prepare a separate title page and an anonymized manuscript for double-anonymous review. Limit the abstract to 250 words and normally keep the manuscript within 15 printed pages (about 10,000 words). Disclose generative AI assistance in manuscript preparation, including Feynman’s role. Document the three experimental Decision LLMs separately in Methods. Human authors must verify all sources and results.

- **Introduction and related work.** Relate RQ5 to Wei et al. on LLM forecast selection and RQ2 to the selector, review-period and penalty studies in Section 1. Explain the replenishment decision before introducing forecast families.
- **Methods.** Explain the three frozen Decision LLMs, hardware pilot, same-item baselines and separate panel screen in the main text. Publish the sample procedure, exact calendar, information available at each decision, model scopes, tuning budgets, buffer calculation and continuous inventory equations.
- **Results.** Address all five questions. Lead with each arm versus same-item minimum cost at 95% validation fill by dataset, then unrestricted RQ2. Report the separate direct comparisons and any feasibility gaps. Report COMB_TOP3 for RQ5 and RQ2 and META_LGBM for RQ5 descriptively. Show the remaining selector comparisons, portfolio constraints and RQ3. Present RQ4 sensitivities and RQ1 benchmarks as supporting evidence. Put prompts, model versions, fallback logic and detailed diagnostics in a technical appendix. Include null and negative findings, actual service, convergence and resource costs. Distinguish preselected choices from retrospective winners.
- **Discussion.** Explain whether different inventory costs arise from bias, shortage exposure or extra stock. Cross-family comparisons cannot isolate parameter size from architecture, training and tokenization. Diagnose holiday-to-spring regime transfer from 15 December 2015–11 January 2016 (major US retail holidays and M5 Christmas store closures) and report per-item-store 95% fill infeasibility rates. Avoid causal claims unless the comparison isolates the mechanism.
- **Limitations.** Discuss sales censoring, short test coverage, overlapping forecasts, single-seed training, limited tail calibration, the sampled M5 panel, normalized costs, absence of real replenishment records and reuse of previously explored datasets.

### Minimum evidence package

| Output | Contents |
|---|---|
| Dataset and protocol record | Source hashes, sample IDs, dates, split chart, configuration and decision log |
| Forecast results | Six metrics, signed bias, sample sizes, fallback counts, runtimes and confidence intervals |
| Inventory results | Matched and full-horizon choices, eligible sets, infeasibility, cost components, lost units, product shortfalls, fixed versus reselected review comparisons and grid winners |
| Hardware feasibility | Separate pilot manifests, cases, token counts, cold and warm timings, memory headroom, validity, repeat and permutation checks, fixture results, projections, recovery and gate decisions |
| Core RQ5 selection and replay | Per-arm checkpoint manifests, prompt and decoding lock, masked inputs and mapping, weekly scores, evidence codes, shared hashes, raw responses, three separate frozen ledgers with completion status, exceptions, runtime, memory and offline replay report |
| Core comparisons | Per-dataset RQ5 full and genuine-choice tables, item baselines including median cost, RQ2 unrestricted portfolio contrast, service trade-offs, paired intervals and eight-slot primary Holm table |
| Direct comparisons | Matched cross-model logs, six-slot secondary Holm table, paired cost and fill intervals, failure, stability, agreement and disagreement diagnostics, timing, memory and non-estimable slots |
| Figures | Model choices by SKU and store, paired cost and fill differences against the item cost rule, forecast accuracy versus cost, holding versus shortage costs, cost-service curves, review-frequency comparison and sensitivity heatmaps |
| Model package | Registry, verified artifacts, preprocessing states, inference examples and replay report |
| Reproduction package | Dependency lock, source code version, run manifests, checksums, tests, rebuild instructions and mapping from manuscript claims to evidence |

**Current boundary.** Protocol v1.0 is locked and ready for Stage 1 implementation. Training, model export and manuscript writing remain future stages.
