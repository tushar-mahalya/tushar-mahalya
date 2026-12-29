# Tushar Sharma

I build LLM and retrieval systems: answers grounded in cited sources, retrieval that respects permissions, and the infrastructure around them. I'm an AI Engineer at Ascendion, working on the backend of a voice assistant that resolves customer queries for a global bank, built on Neo4j, pgvector, Vertex AI and FastAPI.

[Website](https://tusharsharma.dpdns.org/) · [LinkedIn](https://www.linkedin.com/in/tushar-5harma/) · [Email](mailto:tusharmahalya@gmail.com)

## Things I've built

<p align="center">
<a href="https://github.com/docanchor/docanchor"><img src="https://raw.githubusercontent.com/docanchor/docanchor-docs/main/site/og.png" alt="Docanchor" width="400" height="210"></a>
<a href="https://github.com/tushar-mahalya/kdev"><img src="https://raw.githubusercontent.com/tushar-mahalya/kdev/main/docs/assets/social-preview.png" alt="kdev" width="400" height="210"></a>
<br>
<a href="https://github.com/tushar-mahalya/ledger_rag"><img src="assets/build-ledger-rag.svg" alt="Ledger RAG" width="400" height="210"></a>
<a href="https://github.com/tushar-mahalya/Jan-Setu"><img src="assets/build-jan-setu.svg" alt="Jan Setu" width="400" height="210"></a>
</p>

<div align="right">

<details>
<summary>About these projects</summary>

| Project | What it is |
|:--|:--|
| [Docanchor](https://github.com/docanchor/docanchor) | Architecture docs for AI coding agents that stay in step with the code. In a 72-session benchmark, agents using it needed 31% fewer input tokens at 32% lower cost than with no docs. |
| [kdev](https://github.com/tushar-mahalya/kdev) | A Kaggle notebook as a remote dev box you can SSH or VS Code into, with files that persist between sessions. <code>uv tool install kdev-cli</code> |
| [Ledger RAG](https://github.com/tushar-mahalya/ledger_rag) | Evidence-first RAG over financial disclosures: hybrid retrieval in Qdrant, server-side tenant permissions, and an answer gate that abstains on uncited paragraphs. |
| [Jan Setu](https://github.com/tushar-mahalya/Jan-Setu) | Turns a WhatsApp voice note or web form into a routed, deduplicated municipal grievance. A five-person course project. |

</details>

</div>

## Open source

I fix bugs in the Python data and ML libraries I rely on, mostly ones that fail silently or return wrong results.

<!-- OSS:START -->
<p align="center">
  <a href="https://github.com/search?q=is%3Apr+is%3Amerged+author%3Atushar-mahalya+-user%3Atushar-mahalya+-org%3Adocanchor+-org%3Akdev-cli+-org%3ALedger-RAG&type=pullrequests">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/oss-dark.svg">
      <img alt="Open-source projects I have contributed to" src="assets/oss-light.svg" width="840">
    </picture>
  </a>
</p>

<div align="right">

<details>
<summary>All merged PRs</summary>

| Project | Contribution | Merged |
|:--|:--|:-:|
| [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels) | [BUG: Handle missing values in zero-inflated models](https://github.com/statsmodels/statsmodels/pull/12612) | Dec 2026 |
| [narwhals-dev/narwhals](https://github.com/narwhals-dev/narwhals) | [fix: sample from all rows on the PyArrow backend](https://github.com/narwhals-dev/narwhals/pull/4383) | Dec 2026 |
| [uber/causalml](https://github.com/uber/causalml) | [Draw the random baseline of lift plots flat at the overall lift](https://github.com/uber/causalml/pull/1175)<br><sub>The dashed "Random" line in lift plots climbed from 0, so it understated what random targeting gives you. Lift is an average, so the line is now flat at the overall lift; gain and Qini plots are unchanged.</sub> | Dec 2026 |
| [WenjieDu/PyPOTS](https://github.com/WenjieDu/PyPOTS) | [fix(cli): write loadable defaults in the model config template](https://github.com/WenjieDu/PyPOTS/pull/1022)<br><sub>The config that pypots-cli model config generates couldn't be used by pypots-cli train, because defaults like the optimizer were written as Python class text. They are now written in a form train can read, or left to the model's own default.</sub> | Dec 2026 |
| [WenjieDu/PyPOTS](https://github.com/WenjieDu/PyPOTS) | [fix(cli): evaluate anomaly detection results saved by predict()](https://github.com/WenjieDu/PyPOTS/pull/1021)<br><sub>pypots-cli evaluate couldn't read the results that the anomaly detectors' own predict() returns. It now accepts them and flattens the labels to match.</sub> | Dec 2026 |
| [WenjieDu/PyPOTS](https://github.com/WenjieDu/PyPOTS) | [Label the time axis and keep the font size local in plot_data](https://github.com/WenjieDu/PyPOTS/pull/1008)<br><sub>plot_data never drew its "time" axis label, and it changed the global font size for every figure made after it. The label now goes on the lowest panel of each column, and the font size only applies inside the plot.</sub> | Dec 2026 |
| [WenjieDu/PyPOTS](https://github.com/WenjieDu/PyPOTS) | [Fix plot_data crashing when the grid has a single row or column](https://github.com/WenjieDu/PyPOTS/pull/1003)<br><sub>plot_data crashed with a TypeError whenever the grid had a single row or column, the natural choice for a few features. The axes are now always a 2-D grid, so any shape works.</sub> | Dec 2026 |
| [scikit-learn-contrib/category_encoders](https://github.com/scikit-learn-contrib/category_encoders) | [Accept pyarrow-backed targets in WOEEncoder and binary JamesSteinEncoder](https://github.com/scikit-learn-contrib/category_encoders/pull/658)<br><sub>On pandas 3, WOEEncoder and the binary JamesSteinEncoder raised a TypeError on ordinary 0/1 targets backed by pyarrow. The target check now converts the values to NumPy first, so they encode like any other integer target.</sub> | Dec 2026 |
| [feast-dev/feast](https://github.com/feast-dev/feast) | [fix: Don't let an older write overwrite a newer value in the SQLite online store](https://github.com/feast-dev/feast/pull/7427)<br><sub>The SQLite online store kept whatever was written last, so materializing an older window or a late push rolled features back to stale values. A row is now only replaced by one with the same or a newer event time.</sub> | Dec 2026 |
| [feast-dev/feast](https://github.com/feast-dev/feast) | [fix: Clear a project's infra from the file registry when the project is deleted](https://github.com/feast-dev/feast/pull/7228)<br><sub>After feast teardown, the file registry still kept stale infra records, so a subsequent feast apply skipped recreating online-store tables. Teardown now removes only the torn-down project's tracked infra.</sub> | Nov 2026 |
| [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) | [fix(react): retry when a tool call cannot be parsed](https://github.com/StarTrail-org/LEANN/pull/587)<br><sub>When a model wrote a tool call in a slightly different form, leann react gave up without searching and returned the model's own reasoning as the answer. The agent now shows the model the formats it can read and lets it try again.</sub> | Dec 2026 |
| [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) | [fix(api): write the BM25 index in build_index_from_arrays](https://github.com/StarTrail-org/LEANN/pull/589)<br><sub>prebuild_bm25 was ignored when building from your own embeddings, so keyword search failed if the index sat in a read-only folder. The BM25 index is now written at build time there too.</sub> | Dec 2026 |
| [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) | [fix(cli): don't skip directories that only share a prefix with a submodule](https://github.com/StarTrail-org/LEANN/pull/588)<br><sub>Building an index skipped any folder whose name was the start of a submodule path, so src was dropped because of src/vendor/zlib. Submodule paths are now compared whole.</sub> | Dec 2026 |
| [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) | [fix(chat): return the completion when a chat response has no usage](https://github.com/StarTrail-org/LEANN/pull/503)<br><sub>Chat backends read the token count from responses that don't have to include one, so a valid reply without usage data came back as an error, and leann react treated that error as its final answer. The reply is now returned either way.</sub> | Dec 2026 |
| [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) | [fix(cli): match file extensions case-insensitively in full builds](https://github.com/StarTrail-org/LEANN/pull/485)<br><sub>Full builds skipped files with uppercase extensions like .TXT or .MD, and --file-types was case-sensitive. Extension matching is now case-insensitive, matching incremental builds and watch mode.</sub> | Nov 2026 |
| [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) | [fix(core): widen the candidate pool when metadata filters leave fewer than top_k results](https://github.com/StarTrail-org/LEANN/pull/480)<br><sub>Metadata-filtered search could return fewer than top_k results, or none. The search now widens its candidate pool until enough results match.</sub> | Nov 2026 |
| [posit-dev/great-tables](https://github.com/posit-dev/great-tables) | [fix: draw nanoplots for pandas object columns of numbers](https://github.com/posit-dev/great-tables/pull/1353)<br><sub>fmt_nanoplot() raised a TypeError on pandas object columns of plain numbers, which is what a decimal column read from parquet becomes. It now looks at the values as well as the dtype, so those columns are drawn like any numeric one.</sub> | Dec 2026 |
| [posit-dev/pointblank](https://github.com/posit-dev/pointblank) | [fix: generate datetime and duration columns for dtype-only schemas](https://github.com/posit-dev/pointblank/pull/724)<br><sub>generate_dataset() returned dates for datetime columns and times for durations when the schema came from an existing table, so the data failed its own schema check. The dtype lookup now tries the longer names first.</sub> | Dec 2026 |
| [posit-dev/pointblank](https://github.com/posit-dev/pointblank) | [fix: build the report's extract CSV for Polars duration and object columns](https://github.com/posit-dev/pointblank/pull/723)<br><sub>get_tabular_report() crashed when a step had failing rows and the Polars table had a Duration column, because Polars can't write durations to CSV. Duration and object columns are now converted to text for the report's CSV download.</sub> | Dec 2026 |
| [posit-dev/pointblank](https://github.com/posit-dev/pointblank) | [fix: apply segments= and pre= on PyArrow tables](https://github.com/posit-dev/pointblank/pull/593)<br><sub>On PyArrow tables, segments= didn't filter, so every segment was checked against all rows, and segments='col' and pre= errored. All three now behave as on pandas and Polars.</sub> | Nov 2026 |
| [apache/hamilton](https://github.com/apache/hamilton) | [Fix PrintLn KeyError for nodes that run with a task id](https://github.com/apache/hamilton/pull/1840)<br><sub>PrintLn stored each node's start time under its task id but deleted it under the bare node name, so every Parallelizable/Collect dataflow using it crashed with a KeyError. It now deletes the entry under the key it was stored with.</sub> | Dec 2026 |
| [apache/hamilton](https://github.com/apache/hamilton) | [Treat pandas objects with unhashable cells as unhashable in cache fingerprinting](https://github.com/apache/hamilton/pull/1829)<br><sub>With caching on, a node returning a pandas DataFrame or Series with list, dict or set cells crashed the whole run with an unhashable-type error. Those results are now fingerprinted as unhashable, so the run goes through and the cache just logs a warning.</sub> | Nov 2026 |
| [unionai-oss/pandera](https://github.com/unionai-oss/pandera) | [fix(ibis): avoid notnull() that compiles to invalid SQL with sqlglot>=30.34](https://github.com/unionai-oss/pandera/pull/2701)<br><sub>sqlglot 30.34 started rendering ibis's notnull() as IS (NOT NULL), which DuckDB rejects and SQLite silently gets wrong, turning pandera's ibis CI red. The ibis checks now use ~isnull(), which compiles correctly with any sqlglot.</sub> | Dec 2026 |
| [pydata/xarray](https://github.com/pydata/xarray) | [Don't pass reduction kwargs to coord_func in Coarsen reductions](https://github.com/pydata/xarray/pull/11938)<br><sub>Coarsen reductions passed their keyword arguments to the coordinate reductions too, so coarsen(...).sum(min_count=1) or std(ddof=1) raised a TypeError on any array with a coordinate along the coarsened dimension. The arguments now go only to the data reduction.</sub> | Dec 2026 |
| [pydata/xarray](https://github.com/pydata/xarray) | [Pin python-xxhash<4 in the min-versions environment](https://github.com/pydata/xarray/pull/11939)<br><sub>python-xxhash 4 broke the minimum-versions CI job for every PR. Pinned it there so the job tests the oldest supported versions again.</sub> | Nov 2026 |
| [tslearn-team/tslearn](https://github.com/tslearn-team/tslearn) | [[MRG] Ignore NaN padding of init_barycenter in dtw_barycenter_averaging](https://github.com/tslearn-team/tslearn/pull/837)<br><sub>Passing a NaN-padded series from a variable-length dataset as init_barycenter made DBA divide by zero, returning NaN rows or no barycenter at all depending on max_iter. The barycenter size is now read after the padding is stripped, and list inits work too.</sub> | Dec 2026 |
| [algorithmicsuperintelligence/openevolve](https://github.com/algorithmicsuperintelligence/openevolve) | [fix(examples/algotune): validate candidates against the reference task](https://github.com/algorithmicsuperintelligence/openevolve/pull/638)<br><sub>The AlgoTune example evaluators trusted the evolved program's own is_solution, so a candidate could return garbage, rewrite its check and score full correctness. Evaluators now validate against the reference task and hand candidates a copy of the problem.</sub> | Dec 2026 |
| [algorithmicsuperintelligence/openevolve](https://github.com/algorithmicsuperintelligence/openevolve) | [fix(controller): raise when checkpoint_path does not exist instead of starting fresh](https://github.com/algorithmicsuperintelligence/openevolve/pull/615)<br><sub>Resuming from a checkpoint path that didn't exist silently started a fresh run. It now raises, so a typo in the path can't quietly restart a long run from scratch.</sub> | Nov 2026 |
| [algorithmicsuperintelligence/openevolve](https://github.com/algorithmicsuperintelligence/openevolve) | [fix(evaluator): give evaluations a free worker after a timeout](https://github.com/algorithmicsuperintelligence/openevolve/pull/611)<br><sub>A timed-out evaluation kept the only worker thread busy, so every program after it timed out too. Timeouts now get a fresh executor.</sub> | Nov 2026 |
| [skrub-data/skrub](https://github.com/skrub-data/skrub) | [FIX - ToDatetime: parse "Z"-suffixed and "+HH" offset strings with polars](https://github.com/skrub-data/skrub/pull/2456)<br><sub>ToDatetime failed on polars timestamp strings ending in Z or +HH offsets because polars' strict %z rejected formats pandas inferred. It now maps %z to chrono's %#z for polars parsing.</sub> | Nov 2026 |

</details>

</div>
<!-- OSS:END -->

## Background

### Experience

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/bg-experience-dark.svg">
    <img alt="Experience: Associate Engineer, Generative AI / ML at Ascendion (Jul 2024 to present, full-time, Pune), serving Cisco Systems as IT Engineer (Nov 2025 to present, remote) and Citi as Developer Senior (Aug 2024 to Nov 2025)" src="assets/bg-experience-light.svg" width="840">
  </picture>
</p>

### Education

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/bg-education-dark.svg">
    <img alt="Education: Dual Diploma in Data Science and Programming, IIT Madras (2022 to 2025), covering a Diploma in Data Science and a Diploma in Programming; B.Sc. in Electronics, DAV College, CSJMU (2018 to 2021)" src="assets/bg-education-light.svg" width="840">
  </picture>
</p>

### Tech stack

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/bg-stack-dark.svg">
    <img alt="Tech stack. AI, ML and DL: PyTorch, TensorFlow, scikit-learn, Hugging Face, LangGraph, LangChain, LlamaIndex, vLLM; Backend: Python, FastAPI, Pydantic, GraphQL, MCP, SQLAlchemy; Data: pandas, NumPy, pgvector, Qdrant, Neo4j, MongoDB, Redis; Infra and MLOps: Docker, Kubernetes, AWS, Vertex AI, MLflow, GitHub Actions, OpenTelemetry, Prometheus, Grafana; Agentic harness: Claude Code, Codex, OpenCode, Antigravity, Herdr" src="assets/bg-stack-light.svg" width="840">
  </picture>
</p>
