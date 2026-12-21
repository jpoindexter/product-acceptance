# Sources and coverage

These are independently written procedures for software projects. The [catalog](catalog.md) links each to its source identifiers. Page references count PDF pages from one, including front matter, and may include the start of the next topic. Specific examples, safeguards and output formats are adaptations for this toolkit. No PDFs, extracted text, screenshots, book code or exam materials are bundled.

## BDD in Action

John Ferguson Smart and Jan Molak, [BDD in Action, Second Edition](https://www.manning.com/books/bdd-in-action-second-edition), Manning, 2023. The supplied 490-page edition has 16 chapters. Numbered references use the book's section identifiers. The full text layer was screened programmatically with targeted reading. Unlimited OCR was used on pages 64, 125, 177, 185, 189, 346, 401 and 461 to supplement the text layer. Diagram labels and OCR are fallible.

A separate command needs a distinct task, decision or artifact. Group framework variants, examples and concepts with the procedure that uses them. Exclude promotional material, isolated syntax, library history and repeated demonstrations.

| Pass | Focus | Added |
|---|---|---:|
| 1 | Workflows from the 16 chapters | 64 |
| 2 | Compare bottom-level numbered sections with procedures, including pending work and collections | 4 |
| 3 | Repeated terminology and body examples, including localization and delayed outcomes | 4 |
| 4 | Index and cross-chapter gaps including adapter design and release selection | 4 |
| 5 | Worked service design and the inner development loop | 2 |
| 6 | Unnumbered headings and listings including run events and activation | 3 |
| 7 | Reconcile sections, body headings, examples and repeated techniques against existing outputs | 0 |

239 of 240 bottom-level numbered sections have a procedure reference. Section 1.4 introduces the rest of the book. Several sections support more than one procedure. The stopping point is no additional distinct workflow found under this criterion. It cannot establish that every possible interpretation has been exhausted.

## Testing techniques

The [ISTQB® Certified Tester Foundation Level syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) (2024) is a reference for the test terminology and techniques. Copyright in the syllabus belongs to ISTQB® and the credited authors. The v4.0.1 credits list Renzo Cerquozzi, Wim Decoutere, Jean-François Riverin, Arnika Hryszko, Martin Klonk, Meile Posthuma, Eric Riou du Cosquer, Adam Roman, Lucjan Stapp, Stephanie Ulrich and Eshraka Zakaria. See page 2 for full credits and conditions. This independent toolkit has no affiliation, endorsement or accreditation and is intended for practical work, outside certification training.

Screened 78 pages including all six instructional chapters. Used the text layer and supplemental Unlimited OCR on pages 41 and 42. Matched the 64 FL objectives to 49 initial procedures. Checking the body for techniques within those objectives added phase completion, acceptance modes, Each Choice coverage and pair testing. A final objective and technique comparison yielded no further distinct tasks. The catalog abbreviates FL identifiers by omitting the FL- prefix. Some objectives describe concepts, so the corresponding workflows apply them to project decisions.

## Companion snapshots

The seven bundled SKILL.md files in `.companions` are snapshots of existing workflows for release slicing and outcome measurement (User Story Mapping), functional acceptance (Software Project Management Foundations), Factory verification, Agent Operations evaluation, user testing and product review. They retain their identifiers and source notes. The installer preserves matching existing installations. Compare differences manually before replacing any independently maintained skill.

## Verification limits

Catalog discovery and source coverage are structural checks. They do not measure performance on every task. Use a disposable project and test the actual behavior before relying on any result.

## Modern Software Testing Techniques

István Forgács and Attila Kovács, [Modern Software Testing Techniques](https://doi.org/10.1007/978-1-4842-9893-0), Apress, 2024. The [94 procedures](catalog.md#modern-software-testing-techniques) cite one-based PDF pages in the supplied 277-page edition. The book also calls optimized domain testing (ODT) general predicate testing. Here the prefix `mst-` distinguishes this collection from existing ISTQB and BDD commands.

All pages were screened from the embedded text, with targeted reading of procedures and examples. Unlimited OCR supplemented PDF pages 65, 71, 99, 110, 113, 121, 147, 158, 164, 170, 178, 202, 234, 258 and 259. Some diagrams yielded only captions. Text, adjacent explanations and example paths were used to check their meaning. Source documents, OCR and copied listings are excluded.

| Pass | Focus | New procedures |
|---|---|---:|
| 1 | Main chapter methods, decisions, artifacts and examples | 50 |
| 2 | Section gaps, index terms and appendices including alternative models, sampling and cost | 11 |
| 3 | Procedures embedded in explanations including fixtures, path-dependent results and mutation contrasts | 6 |
| 4 | Cross-check of contents, index, body candidates, examples and existing procedures | 0 |

The final pass found no additional distinct task with its own decision or deliverable. This is a practical stopping rule. Automated screening can miss nuances. Repeated examples, tool shortcuts, isolated definitions and reading-time suggestions do not warrant commands. The comparison appendices inform `mst-benchmark-models`. The algorithm listing informs the reduction exercise in `mst-delta-debug`. The tool format is documented in `mst-odt-input` for offline preparation.

### Overlap and limits

Keep using the existing ISTQB workflows for test planning, traceability, ordinary partitions, Each Choice, basic state coverage, defect reports and test completion. Use the BDD workflows for discovery, Gherkin and binding executable examples. New procedures focus on choosing models, exercising interactions, identifying missing witnesses and reducing failures. They are original practical adaptations. The book's reported detection rates are specific to its examples.

Boundary procedures assume a known precision, valid domain and reachable inputs. Verify the wording and the comparison independently, especially at equality. For example, the verbal and symbolic limits on PDF page 170 disagree about equality. Do not silently adopt either version as product policy. High coverage under a chosen fault model cannot establish correctness, safety certification or release authorization.

## Evals for AI Engineers

Shreya Shankar and Hamel Husain, *Evals for AI Engineers: Systematically Measuring and Improving AI Applications*, O’Reilly, first edition, October 2026. The supplied 247-page file includes 12 chapters, bibliography, index and colophon. The [catalog](catalog.md#evals-for-ai-engineers) includes 129 original procedures and lists one-based PDF pages. These are practical adaptations, including conservative handling of missing observations and unstable estimates.

The full text layer was screened programmatically with targeted reading of procedures, examples and limitations. Unlimited OCR ran locally on all 32 pages with embedded images, including the cover. PDF pages 1, 3, 10, 22, 26, 52, 54, 74, 96, 104, 109, 110, 118, 130, 132, 138, 140, 147, 149, 156, 166, 175, 182, 189, 191, 192, 193, 195, 196, 212, 214 and 216 were processed. Some diagrams produced only captions. Figures on pages 54, 74, 130, 156, 191, 195 and 216 were also inspected visually.

| Pass | Search for distinct decisions or outputs | Added |
|---|---|---:|
| 1 | Core workflows across all twelve chapters | 66 |
| 2 | Gaps in sections, footnotes, implementation guidance and troubleshooting | 21 |
| 3 | Decision points in examples, review practices and index entries | 9 |
| 4 | Counterexamples involving judge bias, conversation context, product outcomes and changing criteria | 4 |
| 5 | Reconcile body headings, remaining page spans, candidate sentences, figures, index and neighboring skills | 0 |

The final pass matched 199 body heading spans to workflow pages or their parent procedures. This is a coverage check. It cannot prove that every nuance was identified. The application context on page 20 informs the improvement loop. Iterative retrieval on page 145 fits the retrieval and loop checks. Part dividers, background on training, repeated examples, isolated terminology, research directions and vendor-specific syntax do not require new commands.

Keep `aops-evaluate` for the agent’s actual task outcome, `istqb-baseline` for the general test configuration and `mst-flaky-window` for timing-dependent reproduction. The new family addresses AI-specific measurements, including prompt and retrieval effects, label instability and uncertainty in estimated rates. The [worked cases](evals-examples.md) use invented data. No production service, model or judge was qualified by creating the pack.

## Loop Engineering Playbook

Valenx Press, *The 0→1 Loop Engineering Playbook*, 2026 edition. The supplied 335-page PDF contains 20 chapters and seven appendices. The [178 procedures](catalog.md#loop-engineering-playbook) are original acceptance-oriented adaptations. References use one-based PDF pages including the cover. The [100-pattern index](loop-patterns.md) maps numbered entries to runnable skill instructions, with a distinct destination per pattern.

The full PDF was screened programmatically using its text layer, page by page, with targeted reading of methods, worked decisions, code structure, exercises, tables and appendices. Unlimited OCR ran locally on rendered pages 1, 3, 7, 30, 42, 51, 70, 79, 89, 101, 125, 144, 162, 178, 195, 210, 224, 237, 248, 258, 273, 278, 289, 300, 313, 319 and 335. These include both pages with embedded images and selected text, table and code pages. The book’s snippets were treated as source material and were not executed.

| Pass | Material reconciled | Added |
|---|---|---:|
| 1 | Core methods and decisions in chapters 1–20 | 63 |
| 2 | Frameworks, pattern details, migration and example architectures | 28 |
| 3 | Exercises, test scenarios and interview practice | 20 |
| 4 | Case studies, incident decisions and release artifacts | 7 |
| 5 | Cumulative data exposure and usage metering in implementation examples | 2 |
| 6 | Page coverage, 66 scored walkthrough headings, exercises, glossary, code entry points, pattern IDs and neighboring skills | 0 |

No further distinct workflow surfaced on the final pass. Coverage checks can miss nuance. Source page spans indicate where a procedure is informed by the playbook, not that every sentence in an adaptation occurs there. The table on pages 278–283 is repeated in detail on pages 284–299. Appendices D and E supply terminology and resources. Appendix F’s numbered prompts in this file run from Q1 to Q15 despite its larger advertised count. They inform the interview and engineering procedures. The [routing guide](routing.md#framework-and-template-index) covers all five frameworks and eight template use cases.

The initial pass mapped pattern IDs to 55 distinct destinations. Eight entries reused Evals skills for grading, safety, consistency, confidence, model choice, batching and token limits. The pack’s `aops-evaluate` covers outcome verification. External Agent Operations, loop readiness and replay skills are optional. The new family focuses on designing and testing concrete agent controls. Existing suite instructions and authority remain in force.

Numbers in the book about providers, salaries, costs, thresholds and performance are illustrative. No vendor capability, savings or release readiness is inferred from them. An approval timeout cannot grant permission. The examples use fictional data and no source PDF, extracted text or book implementations are distributed.

## Deeper extraction

The earlier pass tables describe the initial release. The second review looked inside grouped procedures for independently callable decisions, calculations, error diagnoses and counterexamples. Existing commands remain available.

| Source | PDF pages screened | Supplemental Unlimited OCR pages | First candidates | Merged into existing | Further additions | Uncited pages | Last pass | New | Family total |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| BDD | 490 | 205, 250, 307, 349, 417, 446 | 30 | 2 | 2 | 1 | 0 | 31 | 112 |
| Modern testing | 277 | 65, 71, 100, 121, 150, 185, 225, 258 | 26 | 1 | 2 | 0 | 0 | 27 | 94 |
| Evals | 247 | 74, 80, 109, 137, 156, 203 | 28 | 1 | 2 | 0 | 0 | 29 | 129 |
| Loop engineering | 335 | 112, 144, 191, 281, 289, 296 | 53 | 0 | 5 | 0 | 0 | 58 | 178 |

Full-page embedded text, document outlines, headings and candidate examples were screened programmatically. Targeted reading and OCR supplemented this search. On Modern Testing page 65 the OCR returned the caption alone, so the flowchart was checked visually. Similar vocabulary helped locate overlaps but did not determine whether to create a command. Release lineage and driver ownership remain in `bdd-feature-catalog` and `bdd-webdriver-session`. The basic strict threshold stays in `mst-four-point`. Existing single-token normalization stays in `evals-class-confidence`.

The follow-up review surfaced deferred actor notes and asynchronous completion, comparison signatures and competing domain models, section-aware retrieval and excluded probability mass, plus coding, research, deployment and creative evaluation controls. The uncited-page review added automation triage on BDD pages 235–237. The 100 appendix patterns now have 100 different destinations. Eight earlier cross-family routes have loop-specific checks. The [calculator guide](calculators.md) documents operational conventions and limits for the new examples.

A repeat search through the updated catalog, outlines, figure and listing cues, exercises and case studies yielded no additional independently actionable method under this criterion. Repeated demonstrations, named platforms and illustrative numbers stay with the underlying workflow. This is a stopping rule for the supplied editions. It cannot establish exhaustive interpretation, perfect OCR or behavioral validation of every command.
