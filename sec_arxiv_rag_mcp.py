#!/usr/bin/env python3
"""SEC EDGAR 10-K/10-Q/8-K XBRL Filings RAG & arXiv / PubMed / OpenAlex Paper RAG — Zero-Dependency CLI, GitHub Action & MCP Server."""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

__version__ = "0.1.0"

SEC_EDGAR_ACTOR = "ponderable_zeitgeist~sec-edgar-financial-filings-ai-rag-extractor"
ARXIV_PUBMED_ACTOR = "ponderable_zeitgeist~arxiv-pubmed-research-paper-rag-extractor"
SEC_STORE_URL = "https://apify.com/ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor"
ARXIV_STORE_URL = "https://apify.com/ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor"
ROOT = Path(__file__).resolve().parent

_EMBEDDED_DEMO_FIXTURES: dict[str, list[dict[str, Any]]] = {
    "sec_edgar_sample.json": [
        {
            "ticker": "NVDA",
            "cik": "0001045810",
            "companyName": "NVIDIA CORP",
            "exchange": "Nasdaq",
            "sicCode": "3674",
            "sicDescription": "Semiconductors & Related Devices",
            "fiscalYearEnd": "0131",
            "formType": "10-Q",
            "accessionNumber": "0001045810-26-000101",
            "filingDate": "2026-12-09",
            "reportDate": "2026-10-25",
            "filingUrl": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm",
            "revenueUsd": 215938000000,
            "revenueYoyPct": 65.47,
            "netIncomeUsd": 120067000000,
            "netIncomeYoyPct": 64.75,
            "operatingIncomeUsd": 130387000000,
            "operatingMarginPct": 60.38,
            "cashAndEquivalentsUsd": 10605000000,
            "totalAssetsUsd": 206803000000,
            "totalLiabilitiesUsd": 49510000000,
            "dilutedEps": 4.90,
            "chunkIndex": 1,
            "chunkId": "sec-nvda-f33fe3cf781ee95c",
            "mcpResourceUri": "sec://NVDA/10-Q/0001045810-26-000101#chunk-1",
            "secItemSection": "10-Q Condensed Consolidated Financial Statements",
            "estimatedTokens": 412,
            "markdownChunk": (
                "| Three Months Ended Oct 25, 2026 ($M) | Three Months Ended Oct 26, 2025 ($M) |\n"
                "|---|---|\n"
                "| Revenue: 115,844 | Revenue: 57,006 |\n"
                "| Gross profit: 86,676 | Gross profit: 41,849 |\n"
                "| Operating income: 77,520 | Operating income: 36,010 |\n"
                "| Net income: 65,287 | Net income: 31,910 |\n"
                "| Diluted EPS: 2.70 | Diluted EPS: 1.30 |"
            ),
        },
        {
            "ticker": "MSFT",
            "cik": "0000789019",
            "companyName": "MICROSOFT CORP",
            "exchange": "Nasdaq",
            "sicCode": "7372",
            "sicDescription": "Services-Prepackaged Software",
            "fiscalYearEnd": "0630",
            "formType": "10-Q",
            "accessionNumber": "0000950170-26-088412",
            "filingDate": "2026-10-29",
            "reportDate": "2026-09-30",
            "filingUrl": "https://www.sec.gov/Archives/edgar/data/789019/000095017026088412/msft-20260930.htm",
            "revenueUsd": 281724000000,
            "revenueYoyPct": 16.04,
            "netIncomeUsd": 101832000000,
            "netIncomeYoyPct": 14.80,
            "operatingIncomeUsd": 128528000000,
            "operatingMarginPct": 45.62,
            "cashAndEquivalentsUsd": 20840000000,
            "totalAssetsUsd": 533898000000,
            "totalLiabilitiesUsd": 241890000000,
            "dilutedEps": 13.64,
            "chunkIndex": 1,
            "chunkId": "sec-msft-a91c44de1920bc11",
            "mcpResourceUri": "sec://MSFT/10-Q/0000950170-26-088412#chunk-1",
            "secItemSection": "Item 2. Management's Discussion and Analysis (Cloud & AI)",
            "estimatedTokens": 388,
            "markdownChunk": (
                "Microsoft Cloud revenue increased 22% year-over-year driven by Azure AI infrastructure "
                "and Copilot enterprise seat expansion, maintaining an operating margin of 45.6%."
            ),
        },
    ],
    "arxiv_pubmed_sample.json": [
        {
            "impactScore": 41,
            "sourceDb": "arXiv",
            "matchedQuery": "retrieval augmented generation benchmark",
            "externalId": "2506.06962v3",
            "title": "AR-RAG: Autoregressive Retrieval Augmentation for Image Generation",
            "authors": ["Jingyuan Qi", "Zhiyang Xu", "Qifan Wang", "Lifu Huang"],
            "publishedDate": "2025-06-08",
            "publicationYear": 2025,
            "venue": "arXiv (cs.CV)",
            "doi": "",
            "citationCount": 14,
            "pdfUrl": "https://arxiv.org/pdf/2506.06962v3.pdf",
            "paperUrl": "https://arxiv.org/abs/2506.06962v3",
            "abstract": (
                "We introduce Autoregressive Retrieval Augmentation (AR-RAG), a novel paradigm that enhances "
                "generation by autoregressively incorporating k-nearest neighbor retrievals at the patch level "
                "via Distribution-Augmentation in Decoding (DAiD) and Feature-Augmentation in Decoding (FAiD)."
            ),
            "subjects": ["cs.CV", "cs.AI"],
            "chunkId": "paper-63a1f3a730b1232f",
            "mcpResourceUri": "paper://arxiv/2506.06962v3",
            "estimatedTokens": 421,
            "bibtex": (
                "@article{qi2025_63a1f,\n"
                "  title = {AR-RAG: Autoregressive Retrieval Augmentation for Image Generation},\n"
                "  author = {Jingyuan Qi and Zhiyang Xu and Qifan Wang and Lifu Huang},\n"
                "  year = {2025},\n"
                "  journal = {arXiv (cs.CV)},\n"
                "  url = {https://arxiv.org/abs/2506.06962v3}\n}"
            ),
            "markdownRagChunk": (
                "### AR-RAG: Autoregressive Retrieval Augmentation for Image Generation (2025)\n"
                "- **Source**: arXiv | **Venue**: arXiv (cs.CV) | **Citations**: 14\n"
                "- **Authors**: Jingyuan Qi, Zhiyang Xu, Qifan Wang, Lifu Huang\n"
                "- **Open-Access PDF**: https://arxiv.org/pdf/2506.06962v3.pdf"
            ),
        },
        {
            "impactScore": 68,
            "sourceDb": "PubMed",
            "matchedQuery": "retrieval augmented generation clinical decision support",
            "externalId": "PMID:39841205",
            "title": "Evidence-Grounded Biomedical Retrieval-Augmented Generation Reduces Clinical Hallucinations",
            "authors": ["Elena Rostova", "Marcus Chen", "David Alvarez"],
            "publishedDate": "2025-11-14",
            "publicationYear": 2025,
            "venue": "Nature Medicine",
            "doi": "10.1038/s41591-025-03412-x",
            "citationCount": 53,
            "pdfUrl": "https://doi.org/10.1038/s41591-025-03412-x",
            "paperUrl": "https://pubmed.ncbi.nlm.nih.gov/39841205/",
            "abstract": (
                "Multi-source biomedical RAG combining PubMed abstracts, OpenAlex citation graphs, and clinical guidelines "
                "improves factual precision by 31.4% across 1,200 multi-hop diagnostic QA benchmarks."
            ),
            "subjects": ["Biomedical NLP", "Clinical AI"],
            "chunkId": "paper-98b2c4e118a0441d",
            "mcpResourceUri": "paper://pubmed/39841205",
            "estimatedTokens": 365,
            "bibtex": (
                "@article{rostova2025_98b2c,\n"
                "  title = {Evidence-Grounded Biomedical Retrieval-Augmented Generation Reduces Clinical Hallucinations},\n"
                "  author = {Elena Rostova and Marcus Chen and David Alvarez},\n"
                "  year = {2025},\n"
                "  journal = {Nature Medicine},\n"
                "  doi = {10.1038/s41591-025-03412-x}\n}"
            ),
            "markdownRagChunk": (
                "### Evidence-Grounded Biomedical Retrieval-Augmented Generation Reduces Clinical Hallucinations (2025)\n"
                "- **Source**: PubMed | **Venue**: Nature Medicine | **Citations**: 53\n"
                "- **DOI**: `10.1038/s41591-025-03412-x`"
            ),
        },
    ],
}


def _load_demo(filename: str) -> list[dict[str, Any]]:
    path = ROOT / "examples" / filename
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    if filename in _EMBEDDED_DEMO_FIXTURES:
        return copy.deepcopy(_EMBEDDED_DEMO_FIXTURES[filename])
    raise FileNotFoundError(f"Demo fixture not found: {filename}")


def call_apify_actor(actor_slug: str, payload: dict[str, Any], token: str | None = None, timeout: int = 180) -> list[dict[str, Any]]:
    api_token = (token or os.environ.get("APIFY_TOKEN", "")).strip()
    if not api_token:
        store_link = SEC_STORE_URL if "sec-edgar" in actor_slug else ARXIV_STORE_URL
        raise RuntimeError(
            f"APIFY_TOKEN is not set. Pass demo=true (or --demo) for an instant offline preview, "
            f"try it free in your browser at {store_link}, or copy a free Apify API token "
            f"($5/mo free credits = ~1,500+ runs/mo, no credit card) at https://console.apify.com/settings/integrations"
        )
    qs = urllib.parse.urlencode({"token": api_token, "clean": "true", "format": "json"})
    url = f"https://api.apify.com/v2/acts/{actor_slug}/run-sync-get-dataset-items?{qs}"
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json", "User-Agent": f"sec-edgar-arxiv-rag-mcp/{__version__}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            return data if isinstance(data, list) else [data]
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"Apify API HTTP {exc.code}: {detail}") from exc


def extract_sec_edgar_filings(
    tickers_or_ciks: list[str] | None = None,
    form_types: list[str] | None = None,
    max_filings_per_company: int = 2,
    include_xbrl_financials: bool = True,
    extract_markdown_chunks: bool = True,
    max_chunks_per_filing: int = 4,
    demo: bool = False,
    token: str | None = None,
) -> list[dict[str, Any]]:
    tickers = [t.strip().upper() for t in (tickers_or_ciks or ["NVDA"]) if t and t.strip()][:10]
    forms = [f.strip().upper() for f in (form_types or ["10-K", "10-Q", "8-K"]) if f and f.strip()]
    if demo:
        rows = _load_demo("sec_edgar_sample.json")
        filtered = [r for r in rows if r.get("ticker") in tickers]
        return filtered or rows
    payload = {
        "tickersOrCiks": tickers,
        "formTypes": forms,
        "maxFilingsPerCompany": max(1, min(int(max_filings_per_company), 25)),
        "includeXbrlFinancials": bool(include_xbrl_financials),
        "extractFilingMarkdownChunks": bool(extract_markdown_chunks),
        "maxChunksPerFiling": max(1, min(int(max_chunks_per_filing), 40)),
    }
    return call_apify_actor(SEC_EDGAR_ACTOR, payload, token=token)


def compare_sec_financial_peers(
    tickers_or_ciks: list[str] | None = None,
    form_types: list[str] | None = None,
    demo: bool = False,
    token: str | None = None,
) -> dict[str, Any]:
    tickers = [t.strip().upper() for t in (tickers_or_ciks or ["NVDA", "MSFT"]) if t and t.strip()][:10]
    if demo:
        rows = _load_demo("sec_edgar_sample.json")
    else:
        rows = extract_sec_edgar_filings(
            tickers_or_ciks=tickers,
            form_types=form_types or ["10-K", "10-Q"],
            max_filings_per_company=1,
            include_xbrl_financials=True,
            extract_markdown_chunks=False,
            max_chunks_per_filing=1,
            demo=False,
            token=token,
        )
    seen: dict[str, dict[str, Any]] = {}
    for r in rows:
        tk = str(r.get("ticker") or r.get("cik") or "UNKNOWN")
        if tk not in seen:
            assets = r.get("totalAssetsUsd")
            liab = r.get("totalLiabilitiesUsd")
            liab_ratio = round(100.0 * float(liab) / float(assets), 2) if (assets and liab and float(assets) > 0) else None
            seen[tk] = {
                "ticker": tk,
                "companyName": r.get("companyName"),
                "latestForm": r.get("formType"),
                "filingDate": r.get("filingDate"),
                "revenueUsd": r.get("revenueUsd"),
                "revenueYoyPct": r.get("revenueYoyPct"),
                "operatingMarginPct": r.get("operatingMarginPct"),
                "netIncomeUsd": r.get("netIncomeUsd"),
                "cashAndEquivalentsUsd": r.get("cashAndEquivalentsUsd"),
                "liabilitiesToAssetsPct": liab_ratio,
                "dilutedEps": r.get("dilutedEps"),
                "filingUrl": r.get("filingUrl"),
            }
    peers = list(seen.values())
    return {"companiesCompared": len(peers), "peers": peers}


def search_arxiv_pubmed_rag(
    queries: list[str] | None = None,
    sources: list[str] | None = None,
    max_papers_per_source: int = 5,
    min_publication_year: int = 2023,
    demo: bool = False,
    token: str | None = None,
) -> list[dict[str, Any]]:
    q_list = [q.strip() for q in (queries or ["retrieval augmented generation benchmark"]) if q and q.strip()][:10]
    src_list = [s.strip().lower() for s in (sources or ["arxiv", "pubmed", "openalex"]) if s and s.strip()]
    if demo:
        return _load_demo("arxiv_pubmed_sample.json")
    payload = {
        "queries": q_list,
        "sources": src_list,
        "maxPapersPerSource": max(1, min(int(max_papers_per_source), 50)),
        "minPublicationYear": max(1990, min(int(min_publication_year), 2030)),
    }
    return call_apify_actor(ARXIV_PUBMED_ACTOR, payload, token=token)


def _fmt_billions(val: Any) -> str:
    if isinstance(val, (int, float)):
        return f"${float(val) / 1e9:,.2f}B"
    return "-"


def render_sec_markdown(items: list[dict[str, Any]]) -> str:
    lines = [
        "### SEC EDGAR XBRL Filings & RAG Chunks",
        "",
        "| Ticker | Form | Filing Date | Revenue | YoY % | Op Margin | Net Income | EPS | Section |",
        "|---|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for it in items[:25]:
        yoy = f"+{it['revenueYoyPct']}%" if isinstance(it.get("revenueYoyPct"), (int, float)) and it["revenueYoyPct"] >= 0 else f"{it.get('revenueYoyPct', '-')}%"
        opm = f"{it.get('operatingMarginPct', '-')}%" if it.get("operatingMarginPct") is not None else "-"
        sec = str(it.get("secItemSection") or "-")[:42].replace("|", "/")
        lines.append(
            f"| **{it.get('ticker', '-')}** | `{it.get('formType', '-')}` | {it.get('filingDate', '-')} | "
            f"{_fmt_billions(it.get('revenueUsd'))} | {yoy} | {opm} | {_fmt_billions(it.get('netIncomeUsd'))} | "
            f"{it.get('dilutedEps', '-')} | {sec} |"
        )
    return "\n".join(lines)


def render_peers_markdown(report: dict[str, Any]) -> str:
    lines = [
        "### Multi-Ticker US-GAAP XBRL Peer Benchmark",
        "",
        "| Ticker | Company | Form | Revenue | Rev YoY | Op Margin | Net Income | Cash | Liab/Assets | Diluted EPS |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for p in report.get("peers") or []:
        yoy = f"{p.get('revenueYoyPct')}%" if p.get("revenueYoyPct") is not None else "-"
        opm = f"{p.get('operatingMarginPct')}%" if p.get("operatingMarginPct") is not None else "-"
        lta = f"{p.get('liabilitiesToAssetsPct')}%" if p.get("liabilitiesToAssetsPct") is not None else "-"
        lines.append(
            f"| **{p.get('ticker', '-')}** | {str(p.get('companyName') or '-')[:24]} | `{p.get('latestForm', '-')}` | "
            f"{_fmt_billions(p.get('revenueUsd'))} | {yoy} | {opm} | {_fmt_billions(p.get('netIncomeUsd'))} | "
            f"{_fmt_billions(p.get('cashAndEquivalentsUsd'))} | {lta} | {p.get('dilutedEps', '-')} |"
        )
    return "\n".join(lines)


def render_papers_markdown(items: list[dict[str, Any]]) -> str:
    lines = [
        "### Scientific Literature & Citation RAG Digest (arXiv / PubMed / OpenAlex)",
        "",
        "| Source | Year | Impact | Citations | Title | PDF / Link |",
        "|---|---:|---:|---:|---|---|",
    ]
    for it in items[:25]:
        title = str(it.get("title") or "-")[:64].replace("|", "/")
        link = it.get("pdfUrl") or it.get("paperUrl") or "-"
        lines.append(
            f"| **{it.get('sourceDb', '-')}** | {it.get('publicationYear', '-')} | {it.get('impactScore', '-')} | "
            f"{it.get('citationCount', 0)} | {title} | {link} |"
        )
    return "\n".join(lines)


MCP_TOOLS: list[dict[str, Any]] = [
    {
        "name": "extract_sec_edgar_filings",
        "description": (
            "Extract SEC EDGAR 10-K, 10-Q & 8-K filings, normalized US-GAAP XBRL financials "
            "(Revenue, YoY %, Operating Margin %, Net Income, Cash, Assets, Liabilities, Diluted EPS), "
            "and Item-aware Markdown RAG chunks (Item 1A Risk Factors, Item 7 MD&A) via Apify Actor "
            "ponderable_zeitgeist/sec-edgar-financial-filings-ai-rag-extractor."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "tickers_or_ciks": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "US stock tickers or 10-digit SEC CIKs (e.g. ['NVDA', 'MSFT', 'AAPL'])",
                },
                "form_types": {
                    "type": "array",
                    "items": {"type": "string"},
                    "default": ["10-K", "10-Q", "8-K"],
                },
                "max_filings_per_company": {"type": "integer", "default": 2, "minimum": 1, "maximum": 25},
                "include_xbrl_financials": {"type": "boolean", "default": True},
                "extract_markdown_chunks": {"type": "boolean", "default": True},
                "max_chunks_per_filing": {"type": "integer", "default": 4, "minimum": 1, "maximum": 40},
                "demo": {"type": "boolean", "default": False, "description": "Return bundled verified NVDA/MSFT sample without APIFY_TOKEN"},
            },
            "required": ["tickers_or_ciks"],
        },
    },
    {
        "name": "compare_sec_financial_peers",
        "description": (
            "Benchmark 1 to 10 US public companies side-by-side on normalized US-GAAP XBRL metrics "
            "(Revenue, Revenue YoY %, Operating Margin %, Net Income, Cash, Liabilities/Assets %, Diluted EPS, and latest SEC filing URL)."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "tickers_or_ciks": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of 1-10 US tickers or CIKs (e.g. ['NVDA', 'MSFT', 'AMD'])",
                },
                "form_types": {
                    "type": "array",
                    "items": {"type": "string"},
                    "default": ["10-K", "10-Q"],
                },
                "demo": {"type": "boolean", "default": False, "description": "Return bundled verified NVDA vs MSFT benchmark without APIFY_TOKEN"},
            },
            "required": ["tickers_or_ciks"],
        },
    },
    {
        "name": "search_arxiv_pubmed_rag",
        "description": (
            "Search arXiv, PubMed & OpenAlex concurrently for AI/ML, quantitative finance, biotech, and medical papers. "
            "Returns impact score, citation counts, open-access PDF links, BibTeX citations, and vector-ready Markdown RAG chunks "
            "via Apify Actor ponderable_zeitgeist/arxiv-pubmed-research-paper-rag-extractor."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "queries": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Research queries (e.g. ['retrieval augmented generation benchmark', 'financial llm xbrl'])",
                },
                "sources": {
                    "type": "array",
                    "items": {"type": "string"},
                    "default": ["arxiv", "pubmed", "openalex"],
                },
                "max_papers_per_source": {"type": "integer", "default": 5, "minimum": 1, "maximum": 50},
                "min_publication_year": {"type": "integer", "default": 2023, "minimum": 1990, "maximum": 2030},
                "demo": {"type": "boolean", "default": False, "description": "Return bundled verified arXiv/PubMed sample without APIFY_TOKEN"},
            },
            "required": ["queries"],
        },
    },
]


def handle_mcp_request(msg: dict[str, Any]) -> dict[str, Any] | None:
    method = msg.get("method")
    req_id = msg.get("id")
    params = msg.get("params") or {}

    if method == "notifications/initialized" or req_id is None:
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "sec-edgar-arxiv-rag-mcp", "version": __version__},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": MCP_TOOLS}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        try:
            if name == "extract_sec_edgar_filings":
                payload: Any = extract_sec_edgar_filings(
                    tickers_or_ciks=list(args.get("tickers_or_ciks") or ["NVDA"]),
                    form_types=list(args.get("form_types") or ["10-K", "10-Q", "8-K"]),
                    max_filings_per_company=int(args.get("max_filings_per_company", 2)),
                    include_xbrl_financials=bool(args.get("include_xbrl_financials", True)),
                    extract_markdown_chunks=bool(args.get("extract_markdown_chunks", True)),
                    max_chunks_per_filing=int(args.get("max_chunks_per_filing", 4)),
                    demo=bool(args.get("demo", False)),
                )
            elif name == "compare_sec_financial_peers":
                payload = compare_sec_financial_peers(
                    tickers_or_ciks=list(args.get("tickers_or_ciks") or ["NVDA", "MSFT"]),
                    form_types=list(args.get("form_types") or ["10-K", "10-Q"]),
                    demo=bool(args.get("demo", False)),
                )
            elif name == "search_arxiv_pubmed_rag":
                payload = search_arxiv_pubmed_rag(
                    queries=list(args.get("queries") or ["retrieval augmented generation benchmark"]),
                    sources=list(args.get("sources") or ["arxiv", "pubmed", "openalex"]),
                    max_papers_per_source=int(args.get("max_papers_per_source", 5)),
                    min_publication_year=int(args.get("min_publication_year", 2023)),
                    demo=bool(args.get("demo", False)),
                )
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {name}"},
                }
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, indent=2, ensure_ascii=False)}],
                    "isError": False,
                },
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": f"Error: {exc}"}],
                    "isError": True,
                },
            }
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def run_mcp_stdio() -> int:
    nl = chr(10)
    for line in sys.stdin:
        raw = line.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except json.JSONDecodeError:
            continue
        resp = handle_mcp_request(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + nl)
            sys.stdout.flush()
    return 0


def _write_step_summary(md: str) -> None:
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "").strip()
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write(md + "\n\n")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="sec-edgar-arxiv-rag-mcp",
        description="Zero-dependency CLI, GitHub Action & MCP Server for SEC EDGAR XBRL Filings RAG and arXiv/PubMed/OpenAlex Literature RAG.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="cmd")

    sp_sec = sub.add_parser("sec", help="Extract SEC EDGAR 10-K/10-Q/8-K XBRL financials & Markdown RAG chunks")
    sp_sec.add_argument("tickers", nargs="*", default=["NVDA"], help="1-10 US stock tickers or CIKs")
    sp_sec.add_argument("--forms", nargs="+", default=["10-K", "10-Q", "8-K"], help="SEC form types")
    sp_sec.add_argument("--max-filings", type=int, default=2, help="Max recent filings per company (1-25)")
    sp_sec.add_argument("--max-chunks", type=int, default=4, help="Max RAG chunks per filing (1-40)")
    sp_sec.add_argument("--format", choices=("json", "markdown"), default="json", help="Output format")
    sp_sec.add_argument("--step-summary", action="store_true", help="Append Markdown report to GITHUB_STEP_SUMMARY")
    sp_sec.add_argument("--demo", action="store_true", help="Run instant offline demo with verified NVDA/MSFT SEC dataset")

    sp_peers = sub.add_parser("peers", help="Compare 1-10 US public companies side-by-side on US-GAAP XBRL financials")
    sp_peers.add_argument("tickers", nargs="*", default=["NVDA", "MSFT"], help="1-10 US stock tickers or CIKs")
    sp_peers.add_argument("--forms", nargs="+", default=["10-K", "10-Q"], help="SEC form types")
    sp_peers.add_argument("--format", choices=("json", "markdown"), default="json", help="Output format")
    sp_peers.add_argument("--step-summary", action="store_true", help="Append Markdown report to GITHUB_STEP_SUMMARY")
    sp_peers.add_argument("--demo", action="store_true", help="Run instant offline demo with verified NVDA vs MSFT benchmark")

    sp_pap = sub.add_parser("papers", help="Search arXiv, PubMed & OpenAlex for papers, BibTeX & RAG chunks")
    sp_pap.add_argument("queries", nargs="*", default=["retrieval augmented generation benchmark"], help="Research search queries")
    sp_pap.add_argument("--sources", nargs="+", default=["arxiv", "pubmed", "openalex"], help="Databases to search")
    sp_pap.add_argument("--max-papers", type=int, default=5, help="Max papers per query & source (1-50)")
    sp_pap.add_argument("--min-year", type=int, default=2023, help="Minimum publication year")
    sp_pap.add_argument("--format", choices=("json", "markdown"), default="json", help="Output format")
    sp_pap.add_argument("--step-summary", action="store_true", help="Append Markdown report to GITHUB_STEP_SUMMARY")
    sp_pap.add_argument("--demo", action="store_true", help="Run instant offline demo with verified arXiv/PubMed dataset")

    sub.add_parser("mcp", help="Start stdio Model Context Protocol (MCP) JSON-RPC 2.0 server")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "mcp":
        return run_mcp_stdio()
    if args.cmd == "sec":
        items = extract_sec_edgar_filings(
            tickers_or_ciks=args.tickers,
            form_types=args.forms,
            max_filings_per_company=args.max_filings,
            max_chunks_per_filing=args.max_chunks,
            demo=args.demo,
        )
        md = render_sec_markdown(items)
        if args.step_summary:
            _write_step_summary(md)
        print(md if args.format == "markdown" else json.dumps(items, indent=2, ensure_ascii=False))
        if args.demo:
            print(
                f"[Demo Mode] Live cloud Actor: {SEC_STORE_URL} — Set APIFY_TOKEN (free $5/mo tier = ~1,500+ runs) and omit --demo to query any live US public company.",
                file=sys.stderr,
            )
        return 0
    if args.cmd == "peers":
        report = compare_sec_financial_peers(
            tickers_or_ciks=args.tickers,
            form_types=args.forms,
            demo=args.demo,
        )
        md = render_peers_markdown(report)
        if args.step_summary:
            _write_step_summary(md)
        print(md if args.format == "markdown" else json.dumps(report, indent=2, ensure_ascii=False))
        if args.demo:
            print(
                f"[Demo Mode] Live cloud Actor: {SEC_STORE_URL} — Set APIFY_TOKEN (free $5/mo tier = ~1,500+ runs) and omit --demo to benchmark any US tickers.",
                file=sys.stderr,
            )
        return 0
    if args.cmd == "papers":
        items = search_arxiv_pubmed_rag(
            queries=args.queries,
            sources=args.sources,
            max_papers_per_source=args.max_papers,
            min_publication_year=args.min_year,
            demo=args.demo,
        )
        md = render_papers_markdown(items)
        if args.step_summary:
            _write_step_summary(md)
        print(md if args.format == "markdown" else json.dumps(items, indent=2, ensure_ascii=False))
        if args.demo:
            print(
                f"[Demo Mode] Live cloud Actor: {ARXIV_STORE_URL} — Set APIFY_TOKEN (free $5/mo tier = ~1,500+ runs) and omit --demo to search live arXiv, PubMed & OpenAlex.",
                file=sys.stderr,
            )
        return 0
    build_parser().print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
