# 365-day portfolio roadmap

**Window:** 2026-12-11 through 2027-12-10 inclusive (365 calendar days). Dates are planning targets, not a promise of autonomous implementation. Work should be reviewed and committed only when substantive; CI must not generate commits, PRs, or repositories.

## Monthly increments

| Period | Focus | Deliverable and evidence |
|---|---|---|
| Dec 11–Jan 10 | Foundations and reproducibility | Confirm clean setup instructions across all nine repositories; pin compatible dependency ranges; add smoke tests and reproducible seeds. Record actual test outcomes. |
| Jan 11–Feb 10 | Data documentation and classical baselines | Expand synthetic-data schemas/provenance; compare a simple baseline with one classical alternative using a fixed split and documented metrics. |
| Feb 11–Mar 10 | YOLO detection evaluation | Document dataset licensing and label format; add a small, permitted evaluation fixture and report precision/recall/mAP only after measuring it. |
| Mar 11–Apr 10 | Prompt engineering and prompt tests | Add versioned prompt cases, expected properties, and regression tests; measure behavior on recorded fixtures rather than claiming universal quality. |
| Apr 11–May 10 | AI evaluation and safety | Exercise Ragas, Promptfoo, Presidio, and DeepEval through isolated, optional integrations; document which checks ran, unsupported cases, and privacy boundaries. |
| May 11–Jun 10 | Single- and multi-agent orchestration | Add deterministic mocked tool tests, bounded loops, handoff checks, and explicit human approval for consequential actions. |
| Jun 11–Jul 10 | RAG and agentic RAG | Add retrieval fixtures, chunking/source attribution tests, grounded-answer cases, and a baseline retrieval/answer evaluation. |
| Jul 11–Aug 10 | Classification and regression APIs | Add request validation, stable error responses, model/data version reporting, and endpoint tests for churn and house-price examples. |
| Aug 11–Sep 10 | Finance dashboard | Improve keyboard navigation, labels, contrast, responsive behavior, API failure states, and accessibility checks; preserve fictional data and no-advice notice. |
| Sep 11–Oct 10 | Reliability and deployment boundaries | Add Docker smoke checks where practical; document dev/SIT/UAT/prod configuration without secrets; explicitly label unverified external services. |
| Oct 11–Nov 10 | Evaluation and documentation review | Re-run tests, record real measurements with methodology, check licenses/data provenance, and review AI-assisted disclosures and limitations. |
| Nov 11–Dec 10 | Portfolio review and next cycle | Cross-repository link and setup audit, accessibility review, dependency/security updates, and a retrospective based on evidence; draft the next roadmap only after review. |

## Working cadence

Prefer one small, reviewable change at a time. Push and pull-request workflows run the repository's real tests/build. A scheduled workflow in this repository runs the same test suite every other day during the window, gated in UTC; it does not edit files or create commits, PRs, or repositories. CI success is not a substitute for review or evidence.

## Project-specific ongoing improvements

- **data-science-portfolio:** EDA validation, baseline comparisons, data dictionary, reproducibility.
- **yolo-object-detection:** licensed dataset notes, inference smoke tests, measured detection evaluation.
- **genai-prompt-engineering:** prompt versions, test fixtures, output-constraint evaluation.
- **ai-evaluation-safety:** integrations and tests for Ragas, Promptfoo, Presidio, and DeepEval; privacy/safety limits.
- **agent-orchestration-lab:** deterministic single/multi-agent tests, bounded retries, tool permissions and approval.
- **rag-agentic-rag:** retrieval quality, citations, groundedness, agentic tool safety and evaluation.
- **customer-churn-api / house-price-api:** input validation, tests, baseline methodology, API documentation and environment configuration.
- **finance-dashboard:** fictional-data provenance, API integration tests, accessibility and resilient error states.

AI-assisted text and code in this plan and repository are starting points, not verified claims. Update targets based on measured progress and reviewed evidence.
