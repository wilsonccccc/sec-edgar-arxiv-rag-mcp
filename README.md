# SEC EDGAR XBRL Financial Filings & arXiv / PubMed Scientific Literature RAG — MCP Server, CLI & GitHub Action

<!-- mcp-name: io.github.yy3350008-lgtm/sec-edgar-arxiv-rag-mcp -->

[![Install in Cursor](https://img.shields.io/badge/Cursor-1--Click_Install_MCP-000000?logo=cursor)](https://cursor.com/en/install-mcp?name=sec-edgar-arxiv-rag&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyJnaXQraHR0cHM6Ly9naXRodWIuY29tL3l5MzM1MDAwOC1sZ3RtL3NlYy1lZGdhci1hcnhpdi1yYWctbWNwIiwibWNwIl0sImVudiI6eyJBUElGWV9UT0tFTiI6IllPVVJfRlJFRV9BUElGWV9UT0tFTiJ9fQ%3D%3D)
[![Install in VS Code](https://img.shields.io/badge/VS_Code-1--Click_Install_MCP-007ACC?logo=visualstudiocode)](https://insiders.vscode.dev/redirect/mcp/install?name=sec-edgar-arxiv-rag&config=%7B%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22git%2Bhttps%3A//github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp%22%2C%22mcp%22%5D%2C%22env%22%3A%7B%22APIFY_TOKEN%22%3A%22YOUR_FREE_APIFY_TOKEN%22%7D%7D)
[![Release v0.1.0](https://img.shields.io/badge/Release-v0.1.0_(.whl_%2B_.mcpb)-blue)](https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-yy3350008-lgtm-sec-edgar-arxiv-rag-mcp-5f015e7c/badge.svg)](https://www.tensorblock.co/mcp/servers/github-yy3350008-lgtm-sec-edgar-arxiv-rag-mcp-5f015e7c)

**[English](README.md) · [简体中文 Showcase](README_ZH.md) · [Read the Benchmark Tutorial on DEV.to](https://dev.to/yy3350008lgtm/stop-feeding-15-mb-ixbrl-html-to-llms-zero-clone-sec-edgar-xbrl-arxivpubmed-rag-via-mcp-in-1-3706)**

![Terminal Demo](assets/terminal-demo.svg)

## 1-Command Zero-Clone Install (No `git clone`, Zero Dependencies)

Connect **Claude Desktop, Cursor, Windsurf, Cline, VS Code Copilot, or CI pipelines** to official **SEC EDGAR `10-K` / `10-Q` / `8-K` US-GAAP XBRL financials** and **arXiv + PubMed + OpenAlex scientific papers** in one line:

```bash
# 1) uvx — Fastest 1-line run (or prebuilt GitHub Release wheel, <1s, no git needed)
uvx git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp sec NVDA --demo --format markdown
uvx git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp peers NVDA MSFT --demo --format markdown
uvx https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp/releases/latest/download/sec_edgar_arxiv_rag_mcp-0.1.0-py3-none-any.whl papers --demo --format markdown

# 2) npx — For Node.js / TypeScript environments (uses system Python 3.10+)
npx -y github:yy3350008-lgtm/sec-edgar-arxiv-rag-mcp peers --demo --format markdown

# 3) pip — Global / virtualenv CLI install directly from GitHub Release wheel or git
pip install https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp/releases/latest/download/sec_edgar_arxiv_rag_mcp-0.1.0-py3-none-any.whl
# (or: pip install git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp)
sec-edgar-arxiv-rag-mcp sec NVDA --demo --format markdown
```

- **Zero-Install Browser Playground ($5/mo free Apify starter credit = ~1,500+ runs, no card needed):**
  - **[Run SEC EDGAR 10-K/10-Q/8-K XBRL Financial RAG Extractor in Browser](https://apify.com/ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor)** (`ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor`)
  - **[Run arXiv, PubMed & OpenAlex Scientific Paper RAG Extractor in Browser](https://apify.com/ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor)** (`ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor`)
- **1-Click Claude Desktop Extension (`.mcpb`):** Download [`sec-edgar-arxiv-rag-mcp.mcpb`](https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp/releases/latest/download/sec-edgar-arxiv-rag-mcp.mcpb) and double-click to install.

---

## Connect to Claude Desktop, Cursor, Windsurf & VS Code

Grab a free API token (no credit card required) at **[Apify Console → Integrations](https://console.apify.com/settings/integrations)**, then paste either **`uvx`** or **`npx`** into `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

### Option A — `uvx` Zero-Clone MCP Config (Recommended)
```json
{
  "mcpServers": {
    "sec-edgar-arxiv-rag": {
      "command": "uvx",
      "args": [
        "git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp",
        "mcp"
      ],
      "env": {
        "APIFY_TOKEN": "apify_api_your_token_here"
      }
    }
  }
}
```

### Option B — `npx` Zero-Clone MCP Config
```json
{
  "mcpServers": {
    "sec-edgar-arxiv-rag": {
      "command": "npx",
      "args": [
        "-y",
        "github:yy3350008-lgtm/sec-edgar-arxiv-rag-mcp",
        "mcp"
      ],
      "env": {
        "APIFY_TOKEN": "apify_api_your_token_here"
      }
    }
  }
}
```

### Live CLI Examples (With Free `APIFY_TOKEN`)
```bash
export APIFY_TOKEN="apify_api_your_free_token"
uvx git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp sec NVDA AAPL MSFT --forms 10-K 10-Q --format markdown
uvx git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp peers NVDA AMD AVGO TSM --format markdown
uvx git+https://github.com/yy3350008-lgtm/sec-edgar-arxiv-rag-mcp papers "financial llm xbrl" "agentic retrieval augmented generation" --min-year 2024 --format markdown
```

---

## Why Quant, FinTech & AI Research Teams Use This Stack

| Capability | Raw SEC iXBRL HTML + Manual arXiv Scripts | Paid Financial + Academic APIs | **`sec-edgar-arxiv-rag-mcp` + Apify Free Tier** |
|---|---|---|---|
| **Monthly Cost** | $0 + constant parser & rate-limit maintenance | $149–$499/mo | **$0/mo** (~1,500+ runs in $5 free credit, no card) |
| **US-GAAP XBRL Normalization** | Manual tag resolution across `us-gaap:*` taxonomy shifts | Yes | **Normalized Revenue, YoY %, Op Margin %, Cash, Assets, EPS** |
| **iXBRL Bloat Stripping & Item Chunking** | Raw 15 MB iXBRL HTML breaks LLM context windows | Rarely chunked for RAG | **Clean ~450-token Markdown tables (`Item 1A`, `Item 7`, `10-Q`)** |
| **Cross-Database Literature RAG** | Separate XML/REST parsers per database | Separate subscriptions | **Unified arXiv + PubMed + OpenAlex + BibTeX + Open PDF URLs** |

---

## Copy-Paste Prompts for Your AI Agent
1. **Semiconductor Peer XBRL Benchmark:** *"Use `compare_sec_financial_peers` on `NVDA`, `AMD`, `AVGO`, and `INTC`, and rank them by operating margin and YoY revenue growth."*
2. **10-K Risk Factor & MD&A Deep Dive:** *"Call `extract_sec_edgar_filings` for `MSFT` and `AAPL` (`10-K` and `10-Q`), and summarize any new AI capex or supply-chain risk disclosures with exact SEC accession links."*
3. **Systematic Literature Review + BibTeX:** *"Run `search_arxiv_pubmed_rag` for `quantitative finance transformer alpha` since 2024 across arXiv and OpenAlex, and build an evidence table with BibTeX citations."*

---

## Exposed MCP Tools

| Tool Name | Input Parameters | Key Returned Fields |
|---|---|---|
| `extract_sec_edgar_filings` | `tickers_or_ciks` (1–10), `form_types`, `max_filings_per_company`, `include_xbrl_financials`, `extract_markdown_chunks`, `demo` | `revenueUsd`, `revenueYoyPct`, `operatingMarginPct`, `netIncomeUsd`, `cashAndEquivalentsUsd`, `dilutedEps`, `secItemSection`, `markdownChunk`, `filingUrl` |
| `compare_sec_financial_peers` | `tickers_or_ciks` (1–10), `form_types`, `demo` | `companiesCompared`, `peers` (`revenueUsd`, `revenueYoyPct`, `operatingMarginPct`, `netIncomeUsd`, `liabilitiesToAssetsPct`, `dilutedEps`, `filingUrl`) |
| `search_arxiv_pubmed_rag` | `queries`, `sources` (`arxiv`, `pubmed`, `openalex`), `max_papers_per_source`, `min_publication_year`, `demo` | `sourceDb`, `impactScore`, `citationCount`, `title`, `authors`, `venue`, `doi`, `pdfUrl`, `bibtex`, `markdownRagChunk` |

---

## Self-Hosted Commercial Source Suite & Ready-to-Import n8n Workflows

Prefer **air-gapped self-hosting** (zero recurring cloud API usage fees) or **ready-to-import `.n8n.json` automation workflows**?

- **[10-in-1 Zero-Browser AI RAG & B2B Python + FastAPI + MCP Source Suite ($19)](https://6982433085133.gumroad.com/l/ai-rag-b2b-python-mcp-suite)** — Complete standalone commercial Python source for all 10 extraction engines (SEC EDGAR XBRL, Shopify SKU, AI Search/GEO, arXiv/PubMed, B2B Contacts, OpenAPI RAG, YouTube, GitHub, HN Buying Intent), unified FastAPI OpenAPI 3.0 Gateway, stdio MCP Server, and runnable Google Colab notebook.
- **[3x Commercial n8n AI, SEC EDGAR XBRL & Shopify Automation Workflows Pack ($9)](https://6982433085133.gumroad.com/l/n8n-ai-sec-shopify-workflows)** — Production `.n8n.json` templates: 20-Node SEC EDGAR XBRL Financial Risk Alert -> Slack/Sheets, Competitor Shopify Multi-Variant Price-Drop & Restock Monitor -> Slack/Gmail, and Inbound Domain B2B Contact + GEO Score Sales Router.

## License

MIT — [LICENSE](LICENSE)
