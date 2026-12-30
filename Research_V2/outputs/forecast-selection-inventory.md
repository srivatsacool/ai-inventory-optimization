# Choosing retail forecasts by accuracy or inventory cost

**Literature review and journal shortlist · 29 December 2026 · Research V2**

**The International Journal of Production Economics (IJPE) is the strongest initial target.** The paper has a credible economic question if it explains when a retailer should change its selection rule and what that change costs in stockouts and holding costs. If the results mainly show how to evaluate forecasting methods, the International Journal of Forecasting is a closer fit. The ranking reflects fit with the proposed study [15–19].

**The broad claim is already in the literature.** Researchers have tested forecast accuracy against stock outcomes on M5, trained cost-based selectors, and studied service targets in periodic inventory systems [1–4]. **First, would a retailer have paid less in simulation by selecting forecasts on past inventory cost instead of accuracy?** Make both choices before testing, with no minimum service requirement. Then ask what changes when each choice must clear the same measured service target. Test both under daily and weekly ordering with identical weekly forecasts.

## Closest evidence and what it changes

| Study | Evidence | Implication for V2 |
|---|---|---|
| Ono et al. [1] | The study trains selectors on 1,080 M5 product–state series and tests them on 120. Benchmarks learn which method wins on accuracy or inventory cost. Its own approach ranks eight candidates by relative cost under 3-, 7- and 14-day reviews. | The closest published comparison. V2 selects directly from past performance within each dataset and tests the choice on later dates. The proposed eligibility test uses the observed fraction of units filled. Ono et al. use historical error quantiles to set buffers and report both cycle service and unit fill. The proposed distinction is how service determines eligibility. |
| Theodorou et al. [2] | M5 quantile forecasts feed an order-up-to simulation. The strength of the accuracy–cost relationship varies with the cost balance, intermittency, review period and lead time. The study includes 90%, 95% and 99% service settings. | Precedent for those scenarios. Distinguish a policy input from the fraction of units actually filled. The authors include ordering costs, which differ from the proposed V2 cost accounting. |
| Bruzda et al. [3] | The authors estimate base-stock decisions directly for periodic review with a long-run fill-rate requirement. They evaluate the approach on real data. | A minimum fill rate is established territory. Filtering a finite set of forecasters using a short validation window answers a different question and offers no long-run service guarantee. |
| Alshareef [4] | This M5 study uses 500 high-volume California FOODS series, tree models, simple benchmarks, validation-based safety stock and a later test. LightGBM led on average accuracy and default simulated cost. A moving average cost less in some low-penalty scenarios. | Adding boosted trees or sampling 500 series is weak evidence of novelty. Show what changes across different demand patterns and a second dataset. |
| Ulrich et al. [5] | A classifier selects models from previous performance, asymmetric costs and demand features. The e-grocery application compares subsequent shortage and excess costs. | Establishes retail selection using earlier information. Ensure that inventory carries over across decisions and compare per-item rules with the same information. |
| Ibtasham repository manuscript [6] | A public M5 manuscript describes validation-based choices, a later test and comparisons that vary both the forecast and the ordering policy. Its publication status is unconfirmed. | Treat as a close competing design. Separate the benefit of switching models from changing policy. Do not rely on its reported effect sizes as peer-reviewed evidence. |

## What is established, and where results diverge

### Better forecasts can help, but the decision rule matters

Wang and Petropoulos report that selecting or combining statistical and expert forecasts can improve both prediction and inventory performance in pharmaceuticals [7]. A rolling simulation of M3 industry series also found strong performance for forecast combinations [8]. These findings make a simple combination worth considering as an extra benchmark if the protocol can accommodate it.

Kourentzes, Trapero and Barrow instead found that fitting forecasting parameters to inventory outcomes improved inventory performance in a manufacturing case while worsening forecast accuracy [9]. Zhou et al. optimize differentiable approximations of business objectives during training [10]. V2 asks whether to **choose among already fitted forecasts**. It cannot establish the superiority of training a new forecasting model with a cost objective.

The apparent disagreement is informative. A retailer may value one unit of shortage differently from one unit held, and an error score need not reflect that asymmetry. The M5 results vary with that balance [2]. Report shortages and holding costs separately, especially when a cheaper choice fills fewer units. In a 12-product replay, a dynamic policy cut ordering and holding costs by 5.7% while demand-weighted fill fell from 76.1% to 71.5% [20]. That comparison changed the policy, so it cannot isolate a forecast selection effect. Examining both outcomes follows the broader call to evaluate forecasting within inventory control [11].

### A portfolio can pass while individual products fail

Teunter, Syntetos and Babai examine how individual service targets should differ when the business has an overall target [12]. A portfolio that fills 950 of 1,000 units can satisfy a 95% requirement even if one slow-selling item accounts for every missed unit. In V2, report both the total share of requested units supplied and the proportion of product–store pairs falling short. Exclude zero-demand pairs from the latter denominator, count them and retain their holding costs.

Treat the portfolio screen and the exploratory per-product screen as distinct decisions. The first lets strong service for a busy item compensate for poor service elsewhere. The second can exclude an otherwise competitive model after a single missed unit on a low-volume item. Record how often the screen leaves zero, one or several eligible methods. Only the last case allows a choice. Report an empty portfolio set as infeasible. For the exploratory per-item comparison, flag and retain the highest-fill fallback if no method qualifies. Where validation demand is zero, use the preselected portfolio cost rule and flag undefined service. Apply the same exceptions to all three per-item selectors.

### What a large language model (LLM) experiment could establish

Wei et al. study language models as forecast selectors [13]. Duan et al. compare direct language-model decisions with an inventory system that delegates calculations to an optimization tool [14]. Neither result establishes whether an LLM adds value over a simple per-product cost rule in this study. Evaluate the chosen forecasts with a fixed simulator. Give the LLM and both per-product rules the same candidates, historical information and service conditions. Report invalid choices, fallback rates, runtime and results including fallbacks. Keep the comparison exploratory. Local fine-tuning belongs to future work.

## Proposed contribution and tests

These recommendations interpret the [V2 protocol](../RESEARCH_PLAN.md) and subsequent planning decisions. No V2 results were generated for this review. The [planning brief](https://chatgpt.com/space/page_7f39707775248191a6612d4ab5433460) records the portfolio thresholds and expanded LLM experiment.

1. **Specify the decision before testing.** For each dataset, choose one method by mean absolute scaled error (MASE) and one by simulated cost using only validation outcomes. Repeat within each ordering schedule. Apply no service filter in the primary analysis. In the secondary analysis apply the same validation unit-fill screen to both rules at 95%, then repeat at 90% and 99%. A safety-stock percentile is a separate input.
2. **Estimate the cost of the choice.** Subtract the test cost of the cost-selected method from that of the accuracy-selected method over the same 84 operating days. A positive difference favors cost selection. A negative value or a tie is informative. Give paired uncertainty intervals, absolute normalized costs, units lost and achieved fill rates. Count identical selections and distinguish forced ties. Do not turn simulated differences into claims of realized savings.
3. **Separate ordering from forecast updates.** Reuse the same weekly forecast files, initial conditions and demand under both ordering schedules. First hold the method fixed when comparing schedules. Then allow reselection for each schedule. Otherwise a change in model can be mistaken for an effect of ordering frequency.
4. **Test the stability of a short validation window.** The four overlapping 28-day validation forecasts cover 49 distinct days (15 December 2015 to 1 February 2016). Simulated validation cost covers 28 operating days (15 December to 11 January). As a sensitivity check, **reselect** the accuracy winner using just the first seven days of each forecast so the dates match. Compare its subsequent cost with the original choice. For a separate stability check, omit one week at a time from the validation scores and recompute rankings and eligibility. Keep the original daily inventory replay intact, including stock carried across those weeks.
5. **Address competing explanations.** A comparison of 14 distinct methods covers 13 on M5 and 11 on Store Item Demand. Repeat cross-dataset comparisons on the ten shared methods. An additional simple combination or a non-LLM learned selector would strengthen the comparison [1,5,8]. These additions require a protocol decision before any test scores are inspected.
6. **Respect the evidence boundary.** The two datasets were explored in V1. Retune using only the V2 training period and describe a retrospective reanalysis. Sales may conceal unmet demand. Label 95% as a scenario, report actual test misses, and avoid treating the 27 settings per schedule as independent replications.

**If cost selection loses.** If the validation cost winner often loses on later sales, quantify when this happens and whether unstable rankings, few eligible models or a change in ordering schedule accompanies the reversal. These are diagnostics, not proven causes.

## Journal shortlist

Ranked by audience fit, publication precedents, and what the planned study can support. Prices are publisher list prices for optional open access in US dollars before taxes. Each publisher page lists a subscription route with no publication fee [15,17,19]. Check prices and any other charges again before submission. Institutional agreements may reduce open access costs.

| Rank and journal | Why it fits | Submission decision | Optional open access |
|---|---|---|---:|
| 1 · International Journal of Production Economics [15,16] | Connects inventory policies to economic outcomes. Published the inventory-based fitting study [9]. | Lead with the cost of choosing under each ordering schedule, then show how service constraints change the decision. Explain why the effects change and how a retailer could act on them. Prepare a double-anonymized manuscript, normally about 10,000 words or less, with an abstract of at most 250 words. | $4,310 |
| 2 · International Journal of Forecasting [17,18] | Direct precedents in retail selection [5] and inventory evaluation [8]. Especially attractive for an empirical replication and extension. | Lead with what makes a forecast evaluation useful. Prepare an anonymous manuscript, a 100–150 word abstract and reproducible data access instructions. Disclose related work using overlapping data or methods. | $3,500 |
| 3 · European Journal of Operational Research [19] | Has published the M5 comparison [2], a review of the forecasting–inventory divide [11] and research on item-level service [12]. | Consider a submission if the evidence yields a general decision rule or a novel application beyond existing M5 work. A broader model leaderboard alone would make a weak case. Confirm detailed author requirements before formatting. | $3,780 |

**Recommendation.** Start with IJPE as a working target. Reconsider IJF if the central contribution becomes a reproducible evaluation protocol. Keep an AI-use log for Feynman-assisted work, have human authors verify sources and calculations, and distinguish writing assistance from the experimental Decision LLM. Check the chosen journal’s current disclosure requirements before submission [16,18].

## Open questions and review limits

This targeted review uses journal papers, preprints and one public manuscript. Evidence depth varies. Some publisher records exposed abstracts or indexed passages only. 

The portfolio service constraint extends the original V2 file. The workload for the exploratory extension also changes from up to 2,000 to 4,000 initial decisions across the two service conditions. A full-text comparison remains important before claiming priority. The search did not establish whether any study already combines the exact validation screen, paired schedule change and fixed weekly forecast cadence on both datasets. The narrow contribution above is a proposal. See the [search and verification record](forecast-selection-inventory.provenance.md) for limits.

## Sources

1. [Ono et al. (2026). Forecasting model selection for inventory cost reduction. Journal of Industrial and Production Engineering.](https://www.tandfonline.com/doi/full/10.1080/21681015.2026.2750831)
2. [Theodorou, Spiliotis & Assimakopoulos (2025). Forecast accuracy and inventory performance. European Journal of Operational Research.](https://doi.org/10.1016/j.ejor.2024.12.033)
3. [Bruzda, Abbasi & Urbańczyk (2025). Data-driven inventory forecasting in periodic-review inventory systems adjusted with a fill rate requirement. Decision Sciences.](https://onlinelibrary.wiley.com/doi/10.1111/deci.12644)
4. [Alshareef (2026). Evaluating demand forecasting models beyond forecast accuracy. Cogent Business & Management.](https://www.tandfonline.com/doi/full/10.1080/23311975.2026.2776993)
5. [Ulrich et al. (2022). Classification-based model selection in retail demand forecasting. International Journal of Forecasting.](https://doi.org/10.1016/j.ijforecast.2021.05.010)
6. [Ibtasham. Beyond Forecast Accuracy. Public manuscript on GitHub.](https://github.com/Ibtasham/M5-decision-centric-forecasting/blob/main/paper/manuscript_src.md)
7. [Wang & Petropoulos (2016). To select or to combine? International Journal of Production Research.](https://www.tandfonline.com/doi/full/10.1080/00207543.2016.1167983)
8. [Petropoulos, Wang & Disney (2019). The inventory performance of forecasting methods. International Journal of Forecasting.](https://doi.org/10.1016/j.ijforecast.2018.01.004)
9. [Kourentzes, Trapero & Barrow (2020). Optimising forecasting models for inventory planning. International Journal of Production Economics.](https://doi.org/10.1016/j.ijpe.2019.107597)
10. [Zhou, Arik & Wang (2023). Business Metric-Aware Forecasting for Inventory Management. arXiv record.](https://arxiv.org/abs/2308.13118)
11. [Goltsos et al. (2022). Inventory – forecasting: Mind the gap. European Journal of Operational Research.](https://doi.org/10.1016/j.ejor.2021.07.040)
12. [Teunter, Syntetos & Babai (2017). Stock keeping unit fill rate specification. European Journal of Operational Research.](https://doi.org/10.1016/j.ejor.2016.11.017)
13. [Wei et al. (2025). Efficient Model Selection for Time Series Forecasting via LLMs. arXiv record.](https://arxiv.org/abs/2504.02119)
14. [Duan, Hu & Jiang. Ask, Clarify, Optimize. arXiv record.](https://arxiv.org/abs/2601.00121)
15. [IJPE scope and prices](https://www.sciencedirect.com/journal/international-journal-of-production-economics)
16. [IJPE guide for authors](https://www.sciencedirect.com/journal/international-journal-of-production-economics/publish/guide-for-authors)
17. [IJF scope and prices](https://www.sciencedirect.com/journal/international-journal-of-forecasting)
18. [IJF guide for authors](https://www.sciencedirect.com/journal/international-journal-of-forecasting/publish/guide-for-authors)
19. [EJOR scope, article categories and prices](https://www.sciencedirect.com/journal/european-journal-of-operational-research)
20. [Mora et al. (2026). From Prediction to Prescription in Inventory Analytics with Demand-Aware Forecasting and Policy Backtesting. Analytics, Table 8.](https://www.mdpi.com/2813-2203/5/4/60)
