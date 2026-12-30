# Search and verification record

**29 December 2026 · Targeted literature review · [Main report](forecast-selection-inventory.md)**

## Workflow and responsibilities

Used Companion's [Feynman literature-review skill](https://github.com/companion-inc/feynman/blob/main/skills/literature-review/SKILL.md) and [lit workflow](https://github.com/companion-inc/feynman/blob/main/prompts/lit.md) directly in Codex. The upstream GitHub file hashes were `4e28036c71a1af5f014e30c4592ac2beb6defc1e` and `93b6040f0df2dbd42f45d4cf728e132926b15cfb` respectively. Codex supplied web search, GitHub retrieval, and separate researcher, verifier and critical reviewer roles. The standalone Feynman terminal, Pi runtime and specialist search integrations were not installed or run. No V2 experiments, article submissions, or fine-tuning data preparation occurred.

## Scope and screening

Searched publicly indexed research available through 29 December 2026 with no lower publication date. The retained research spans 2016–2026 plus an undated public manuscript. Looked for direct evidence on selecting forecasts before test sales, inventory cost, M5 replenishment policy, periodic review, measured service, and language models for model selection. For journal fit, prioritized publisher scope, prior articles, author instructions and subscription versus optional open access prices.

Representative searches included:

- “M5 inventory performance forecasting utility M5 competition inventory holding costs empirical accuracy”
- “forecast selection inventory cost model selection validation out of sample inventory performance forecast accuracy retail”
- “forecasting inventory fill rate periodic review safety stock target fill rate cycle service level estimation”
- “LLM selecting forecasting methods time series model selection” and “large language model inventory replenishment decisions”
- Exact title and DOI searches for priority records, cited references from Ono et al., and publisher-domain searches for author guides, fees and scope.

**Accepted.** The numbered [bibliography](forecast-selection-inventory.md#sources) contains 15 research sources [1–14,20] and five publisher records [15–19]. The three arXiv records [10,13,14] are cited as retrieved, without an assumption of peer review. The GitHub manuscript [6] is a signal of overlap only. The project protocol and planning brief define the proposed study and do not count as external evidence.

**Screened out or kept as background.** [A class-level hardware study](https://www.mdpi.com/2305-6290/10/10/241) aggregates products into three series. [A multi-criteria manufacturing paper](https://www.tandfonline.com/doi/abs/10.1080/23302674.2026.2764692) addresses several priorities together. [LLM policy design](https://arxiv.org/abs/2609.08071) generates policy classes rather than choosing a forecaster. These address different decisions. Duplicate publisher records, reposts, commercial tutorials and third-party estimates of fees were removed. No exhaustive database export or reproducible count of all search hits is claimed.

## Verification and revisions

- [Research notes](.drafts/forecast-selection-inventory-research-papers.md) record eight articles with access details and independent numbering. The [plan](.plans/forecast-selection-inventory.md) and [initial draft](.drafts/forecast-selection-inventory-draft.md) document the starting scope. Use the final report for conclusions.
- [Source verification](.drafts/forecast-selection-inventory-verification.md) covers references 1–19. The verifier opened eight URLs directly and checked eleven against indexed publisher material. Other accessible copies supplied more detail for [1,7,9]. These checks establish support for the specific statements, not unrestricted full-text access.
- The lead added [20] after checking [Mora et al., Table 8](https://www.mdpi.com/2813-2203/5/4/60) against the researcher’s full-text findings. The 5.7% decline excludes shortage costs. The article reports service falling from 76.1% to 71.5%. It does not isolate forecast selection.
- Independent critique found no fatal issue. Revisions restored unrestricted selection as primary, distinguished infeasible portfolio cases from item-level fallbacks, added a matched-date selection check and clarified overlap with Ono and Alshareef. The calendar comparison derives from sections 4.2 and 7 of the [local protocol](../RESEARCH_PLAN.md).
- No external results were replicated. No evidence establishes priority for V2. Before submission, inspect full methods where only excerpts were accessible, refresh the literature search and recheck fees, including any separate submission charges. Detailed EJOR formatting instructions were not confirmed.
