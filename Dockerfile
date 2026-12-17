FROM python:3.12-slim

LABEL io.modelcontextprotocol.server.name="io.github.yy3350008-lgtm/sec-edgar-arxiv-rag-mcp"

WORKDIR /app
COPY pyproject.toml README.md LICENSE sec_arxiv_rag_mcp.py ./
COPY examples ./examples

RUN useradd --create-home --shell /bin/bash mcpuser
USER mcpuser

ENTRYPOINT ["python3", "/app/sec_arxiv_rag_mcp.py", "mcp"]
