<a href="https://kenimoto.dev"><img src="assets/header.png" alt="Ken Imoto — Software engineer. Testing whether AI is actually usable, with measurements and research." width="100%" /></a>

<p align="center">
  <a href="https://kenimoto.dev"><img src="https://img.shields.io/badge/kenimoto.dev-1E3A5F?style=flat-square&logo=astro&logoColor=white" alt="Website" /></a>
  <a href="https://x.com/kenimo49"><img src="https://img.shields.io/badge/X-1E3A5F?style=flat-square&logo=x&logoColor=white" alt="X" /></a>
  <a href="https://linkedin.com/in/kenimo49"><img src="https://img.shields.io/badge/LinkedIn-1E3A5F?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://zenn.dev/kenimo49"><img src="https://img.shields.io/badge/Zenn-1E3A5F?style=flat-square&logo=zenn&logoColor=white" alt="Zenn" /></a>
  <a href="https://qiita.com/kenimo49"><img src="https://img.shields.io/badge/Qiita-1E3A5F?style=flat-square&logo=qiita&logoColor=white" alt="Qiita" /></a>
  <a href="https://dev.to/kenimo49"><img src="https://img.shields.io/badge/dev.to-1E3A5F?style=flat-square&logo=devdotto&logoColor=white" alt="Dev.to" /></a>
  <a href="https://huggingface.co/kenimo49"><img src="https://img.shields.io/badge/Hugging_Face-1E3A5F?style=flat-square&logo=huggingface&logoColor=white" alt="Hugging Face" /></a>
</p>

I bring AI agents and local LLMs into development and into running a business, then publish what works and what doesn't — as tools, datasets, papers, and books. Where I can, the numbers come with the code to rerun them.

### Measuring RAG

One fictional company's internal documents, used end to end: a dataset to diagnose with, a harness to measure with, an advisor that answers from those measurements, and a video course that walks through all of it.

| | |
|---|---|
| [**Fernlight-RAG-Bench-ja**](https://github.com/kenimo49/Fernlight-RAG-Bench-ja) | 74 internal documents (Word / Excel / PDF) in clean and messy versions, 367 questions — find where your RAG breaks. Also on [Hugging Face](https://huggingface.co/datasets/kenimo49/Fernlight-RAG-Bench-ja) |
| [**rag-retriever-bench**](https://github.com/kenimo49/rag-retriever-bench) | Same corpus, same queries, same metrics — swap only the retrieval backend |
| [**rag-db-advisor**](https://github.com/kenimo49/rag-db-advisor) | Which DB / retriever for your RAG? Answers backed by rag-retriever-bench numbers (MCP + CLI) |
| [**Advanced RAG course**](https://coloso.jp/products/softwareengineer-imoto-jp?utm_source=github&utm_medium=profile&utm_campaign=kenimo49-readme) | Video course (Japanese, Coloso): RAG → knowledge graphs → GraphRAG, measured on the Fernlight documents. Code: [day1-advanced-rag-code](https://github.com/kenimo49/day1-advanced-rag-code) |

### Running coding agents

| | |
|---|---|
| [**opencut-mcp**](https://github.com/kenimo49/opencut-mcp) | Let Claude drive the OpenCut video editor through MCP |
| [**agentseats**](https://github.com/kenimo49/agentseats) | Can this machine take one more Claude Code session? Free seats from memory, pressure, disk, and heat |
| [**bestnext**](https://github.com/kenimo49/bestnext) | From one ledger of everything you could do, today's must-dos — and what can wait, with reasons (CLI + MCP) |
| [**mcp-scorecard**](https://github.com/kenimo49/mcp-scorecard) | Before you install an MCP server: token footprint, tool scoping, security, and name safety |
| [**private-lint**](https://github.com/kenimo49/private-lint) | Git hook that blocks private names from being committed or pushed; patterns never leave your machine |

### kenimoto Claude Code Kit

| | |
|---|---|
| [**compact-ops**](https://github.com/kenimo49/compact-ops) | Keep session state across `/compact` — no lost context, no manual re-briefing |
| [**claude-shift**](https://github.com/kenimo49/claude-shift) | Switch between Claude Code accounts safely; watch 5-hour / weekly usage across them |
| [**hook-chain-lens**](https://github.com/kenimo49/hook-chain-lens) | See how your hooks actually merge and fire across user / project / plugin scopes |

More: [rhythm-lens](https://github.com/kenimo49/rhythm-lens) (rhythm meter for Japanese prose) · [speech-habit-lens](https://github.com/kenimo49/speech-habit-lens) (speech analyzer) · [quake-lens](https://github.com/kenimo49/quake-lens) (aftershock statistics, CLI + MCP) · [historymap](https://github.com/kenimo49/historymap) (YAML → product timeline) · [domain-pre-flight](https://github.com/kenimo49/domain-pre-flight) (domain checks) · [404-games](https://github.com/kenimo49/404-games) · [llmo-guide](https://github.com/kenimo49/llmo-guide) — all products: [kenimoto.dev → Products](https://kenimoto.dev/products/)

### Research

- Rhythmic Monotonization in LLM-Generated Text Is Cross-Lingual — [DOI:10.5281/zenodo.21424904](https://doi.org/10.5281/zenodo.21424904) · [code](https://github.com/kenimo49/llm-rhythm-crosslingual)
- Lexical and Rhythmic Fingerprints of Japanese LLM-Generated Text — [DOI:10.5281/zenodo.21413035](https://doi.org/10.5281/zenodo.21413035) · [code](https://github.com/kenimo49/llm-text-fingerprints-ja)
- When Free Executors Cost More: The Free-Executor Paradox in Iterative LLM Code-Repair Loops — [DOI:10.5281/zenodo.20978074](https://doi.org/10.5281/zenodo.20978074) · [code](https://github.com/kenimo49/free-executor-paradox)
- Excess Vocabulary in Japanese AI-Generated Text — [DOI:10.5281/zenodo.19233934](https://doi.org/10.5281/zenodo.19233934) · [code](https://github.com/kenimo49/excess-vocabulary-ja)
- AI Text Slop: Stylistic Convergence Across Six LLMs — [DOI:10.5281/zenodo.19173035](https://doi.org/10.5281/zenodo.19173035) · [code](https://github.com/kenimo49/ai-text-slop)
- AI Blue: Color Recognition Bias in Vision-Language Models — [DOI:10.5281/zenodo.19159702](https://doi.org/10.5281/zenodo.19159702) · [code](https://github.com/kenimo49/ai-blue-color-bias)

### Books

**[MCP実践セキュリティ](https://kenimoto.dev/ja/books/mcp-security-practice/)** (Impress NextPublishing, 2026) — securing MCP servers before they go to production. Companion tool: [mcp-scorecard](https://github.com/kenimo49/mcp-scorecard).

<table><tr>
<td align="center" width="16%"><a href="https://kenimoto.dev/ja/books/mcp-security-practice/"><img height="190" src="assets/covers/mcp-security-practice.jpg" alt="MCP実践セキュリティ (Impress)" /><br /><sub><b>MCP&nbsp;Security</b><br />Impress</sub></a></td>
<td align="center" width="16%"><a href="https://kenimoto.dev/books/knowledge-graph-practical-guide/"><img height="190" src="assets/covers/knowledge-graph.jpg" alt="The Practical Knowledge Graph Guide" /><br /><sub><b>Knowledge&nbsp;Graph</b></sub></a></td>
<td align="center" width="16%"><a href="https://kenimoto.dev/books/harness-engineering-guide/"><img height="190" src="assets/covers/harness-engineering-guide.jpg" alt="Harness Engineering" /><br /><sub><b>Harness&nbsp;Engineering</b></sub></a></td>
<td align="center" width="16%"><a href="https://kenimoto.dev/books/claude-code-mastery/"><img height="190" src="assets/covers/claude-code-mastery.jpg" alt="Practical Claude Code" /><br /><sub><b>Claude&nbsp;Code</b></sub></a></td>
<td align="center" width="16%"><a href="https://kenimoto.dev/books/context-engineering/"><img height="190" src="assets/covers/context-engineering.jpg" alt="Context Engineering" /><br /><sub><b>Context&nbsp;Engineering</b></sub></a></td>
<td align="center" width="16%"><a href="https://kenimoto.dev/books/harness-code-review/"><img height="190" src="assets/covers/harness-code-review.jpg" alt="Systematizing AI Code Review" /><br /><sub><b>AI&nbsp;Code&nbsp;Review</b></sub></a></td>
</tr></table>

Full catalog (EN / JA / PT / ES): [kenimoto.dev → Books](https://kenimoto.dev/books/)

### Latest writing

<table><tr><td valign="top" width="33%">

### Blog (EN)

<!-- blog starts -->
[Claude Agent SDK vs Claude Code: 3 Axes](https://kenimoto.dev/blog/claude-agent-sdk-vs-claude-code-3-axes/) — 2026-12-23

[CodeGraph Ships 1 MCP Tool by Default, Not 22](https://kenimoto.dev/blog/codegraph-1-mcp-tool-by-default-not-22/) — 2026-12-22

[Claude Code /fast Mode on Opus 4.7: 2x Billing](https://kenimoto.dev/blog/claude-fast-mode-opus-4-7-2x-billing/) — 2026-12-18

[Sakana AI: The One Loop Behind 3 Techniques](https://kenimoto.dev/blog/sakana-ai-how-it-works/) — 2026-12-17

[Flash Attention 3 KV Cache: nanochat in 352 LOC](https://kenimoto.dev/blog/nanochat-inference-engine-flash-attention-3-kv-cache/) — 2026-12-16
<!-- blog ends -->

More on [kenimoto.dev](https://kenimoto.dev/blog/)

</td><td valign="top" width="34%">

### Zenn (JA)

<!-- zenn starts -->
[RAGのリランカーのキャッシュが半分も効かなかった理由は400字の切り方だった](https://zenn.dev/kenimo49/articles/rag-reranker-cache-fixed-chunk) — 2026-12-04

[AIレビューをAGENTS.mdに還流する3経路: 同じ指摘を消す設計](https://zenn.dev/kenimo49/articles/ai-review-agents-md-3-paths) — 2026-12-03

[人間レビューを3ミッションに絞ると、Approveの意味は設計の承認に変わる](https://zenn.dev/kenimo49/articles/human-review-3-missions-approve-shift) — 2026-11-26

[AI生成UIの動きを5パターンに分解したら、AIが絶対にやらない1つが見えた](https://zenn.dev/kenimo49/articles/ai-generated-ui-motion-5-patterns) — 2026-11-19

[技術的に正しい提案が通らない理由は、Cialdiniの4原理の順番にある](https://zenn.dev/kenimo49/articles/tech-proposal-cialdini-4-principles-order) — 2026-11-12
<!-- zenn ends -->

More on [zenn.dev/kenimo49](https://zenn.dev/kenimo49)

</td><td valign="top" width="33%">

### Qiita (JA)

<!-- qiita starts -->
[LLM as a judgeは10通り壊して試す、本番で嘘を言わせないために](https://qiita.com/kenimo49/items/d4f394128ee7f6967e12) — 2026-12-21

[KV量子化2フラグでQwenの文脈8倍、VRAM 95%の壁を抜けた](https://qiita.com/kenimo49/items/076e1faca78657b119ac) — 2026-12-21

[Shai-Hulud が npm に入る7経路、Claude Skillsが最短](https://qiita.com/kenimo49/items/bccbebdf20334c22b27f) — 2026-12-14

[あなたのメルマガ、迷惑メールを送る装置にされていませんか？ボット145件の実例](https://qiita.com/kenimo49/items/9b46a7ce53fa582f1dbb) — 2026-12-14

[人がコードを読まないStrongDMのソフトウェアファクトリーを支える3つの部品](https://qiita.com/kenimo49/items/af06b8b874a2ed06abf9) — 2026-12-08
<!-- qiita ends -->

More on [qiita.com/kenimo49](https://qiita.com/kenimo49)

</td></tr></table>

If this work has saved you time, you can support it through [GitHub Sponsors](https://github.com/sponsors/kenimo49) or [Ko-fi](https://ko-fi.com/kenimo49).

---

<sub>This README rebuilds itself daily via <a href="https://github.com/kenimo49/kenimo49/blob/main/.github/workflows/update-readme.yml">GitHub Actions</a>, pulling from <a href="https://kenimoto.dev/ai/publications.md">kenimoto.dev/ai/publications.md</a> (the AI-readable feed), Zenn, and Qiita. <!-- updated starts -->
Last refreshed: 2026-12-25 00:25 JST
<!-- updated ends --></sub>
