# Stock Quote MCP Server

A Model Context Protocol (MCP) server that provides real-time stock quotes from Yahoo Finance to Claude Desktop.

## Features

- 📈 Real-time stock price data from Yahoo Finance
- 💹 Comprehensive financial metrics including:
  - Current price and daily changes
  - Trading volume and market cap
  - P/E ratio and dividend yield
  - 52-week high/low ranges
- 🎯 Easy integration with Claude Desktop
- 💬 Natural language responses with formatted data

## Prerequisites

- Python 3.11 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- Claude Desktop application

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/py-stock-quote-mcp.git
   cd py-stock-quote-mcp
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

## Claude Desktop Setup

1. Open Claude Desktop

2. Navigate to Settings:
   - On macOS: `Claude` menu → `Settings` → `Developer`
   - On Windows/Linux: `File` menu → `Settings` → `Developer`

3. Click "Edit Config" under "Edit MCP Settings"

4. Add the following configuration to the `mcpServers` object:

   ```json
   {
     "mcpServers": {
       "stock-quote-server": {
         "command": "/path/to/.local/bin/uv",
         "args": [
           "run",
           "--with",
           "mcp[cli]",
           "--with",
           "yfinance",
           "python",
           "/path/to/py-stock-quote-mcp/stockquote-tool.py"
         ],
         "cwd": "/path/to/py-stock-quote-mcp"
       }
     }
   }
   ```

   **Important:** Replace `/path/to/` with your actual paths:
   - For `command`: Use the output of `which uv` to find your uv installation path
   - For the Python script path: Use the full path to `stockquote-tool.py`
   - For `cwd`: Use the full path to the project directory

5. Save the configuration and restart Claude Desktop

## Usage

Once configured, you can ask Claude Desktop questions like:

- "What's the current stock price of AAPL?"
- "Get me a quote for Microsoft"
- "Show me Tesla's stock information"
- "What's GOOGL trading at?"

Claude will use the MCP server to fetch real-time data and provide formatted responses with:
- Current price and percentage changes
- Trading volume and ranges
- Market capitalization
- Financial ratios
- Historical performance data

## Example Response

When you ask about a stock, you'll receive a response like:

> 📈 **Apple Inc. (AAPL)**
>
> The stock is currently trading at **$178.45**, up **$2.30 (1.31%)** from the previous close of $176.15.
>
> **Today's Trading:**
> - Opened at $177.20
> - Day Range: $176.80 - $179.10
> - Volume: 52.3M shares
>
> **Key Metrics:**
> - Market Cap: $2.78T
> - P/E Ratio: 29.45
> - Dividend Yield: 0.50%
> - 52-Week Range: $164.08 - $199.62

## Troubleshooting

If the MCP server fails to connect:

1. **Check your Python version:**
   ```bash
   python --version  # Should be 3.11 or higher
   ```

2. **Verify uv installation:**
   ```bash
   which uv  # Should return the path to uv
   ```

3. **Test the server locally:**
   ```bash
   uv run --with "mcp[cli]" --with yfinance python stockquote-tool.py
   ```

4. **Common issues:**
   - Make sure all paths in the configuration are absolute paths
   - Ensure you have internet connection for Yahoo Finance API
   - Check that both `@mcp.tool()` and `@mcp.prompt()` decorators are present in the code

## Development

The MCP server uses:
- `mcp[cli]` - Model Context Protocol SDK
- `yfinance` - Yahoo Finance API wrapper
- `FastMCP` - High-level MCP server framework

To modify the server, edit `stockquote-tool.py` and ensure you maintain both the tool and prompt decorators.

## License

MIT License - See LICENSE file for details