from mcp.server import FastMCP
import yfinance as yf
from datetime import datetime
from typing import Dict, Any

# Create MCP server
mcp = FastMCP("stock-quote-server")

@mcp.tool()
def get_stock_quote(symbol: str) -> str:
    """
    Get detailed stock quote information from Yahoo Finance.
    
    Args:
        symbol: Stock ticker symbol (e.g., "AAPL", "MSFT", "GOOGL")
    
    Returns:
        Formatted paragraph with stock information
    """
    try:
        # Fetch stock data
        stock = yf.Ticker(symbol.upper())
        info = stock.info
        
        # Get current quote data
        current_price = info.get('currentPrice', info.get('regularMarketPrice', 'N/A'))
        previous_close = info.get('previousClose', 'N/A')
        open_price = info.get('open', info.get('regularMarketOpen', 'N/A'))
        day_high = info.get('dayHigh', info.get('regularMarketDayHigh', 'N/A'))
        day_low = info.get('dayLow', info.get('regularMarketDayLow', 'N/A'))
        volume = info.get('volume', info.get('regularMarketVolume', 'N/A'))
        market_cap = info.get('marketCap', 'N/A')
        pe_ratio = info.get('trailingPE', 'N/A')
        dividend_yield = info.get('dividendYield', 0)
        fifty_two_week_high = info.get('fiftyTwoWeekHigh', 'N/A')
        fifty_two_week_low = info.get('fiftyTwoWeekLow', 'N/A')
        
        # Calculate price change and percentage
        if current_price != 'N/A' and previous_close != 'N/A':
            price_change = current_price - previous_close
            price_change_pct = (price_change / previous_close) * 100
            change_direction = "up" if price_change > 0 else "down"
            change_symbol = "📈" if price_change > 0 else "📉"
        else:
            price_change = 'N/A'
            price_change_pct = 'N/A'
            change_direction = "unchanged"
            change_symbol = "➡️"
        
        # Get company name
        company_name = info.get('longName', symbol.upper())
        
        # Format market cap
        if market_cap != 'N/A':
            if market_cap >= 1_000_000_000_000:
                market_cap_str = f"${market_cap / 1_000_000_000_000:.2f}T"
            elif market_cap >= 1_000_000_000:
                market_cap_str = f"${market_cap / 1_000_000_000:.2f}B"
            elif market_cap >= 1_000_000:
                market_cap_str = f"${market_cap / 1_000_000:.2f}M"
            else:
                market_cap_str = f"${market_cap:,.0f}"
        else:
            market_cap_str = 'N/A'
        
        # Format volume
        if volume != 'N/A':
            if volume >= 1_000_000:
                volume_str = f"{volume / 1_000_000:.2f}M"
            elif volume >= 1_000:
                volume_str = f"{volume / 1_000:.2f}K"
            else:
                volume_str = str(volume)
        else:
            volume_str = 'N/A'
        
        # Format dividend yield
        dividend_str = f"{dividend_yield * 100:.2f}%" if dividend_yield > 0 else "No dividend"
        
        # Format PE ratio
        pe_str = f"{pe_ratio:.2f}" if pe_ratio != 'N/A' else 'N/A'
        
        # Create formatted response
        response = f"""
{change_symbol} **{company_name} ({symbol.upper()})**

The stock is currently trading at **${current_price:.2f}**, {change_direction} **${abs(price_change):.2f} ({abs(price_change_pct):.2f}%)** from the previous close of ${previous_close:.2f}.

**Today's Trading:**
- Opened at ${open_price:.2f}
- Day Range: ${day_low:.2f} - ${day_high:.2f}
- Volume: {volume_str} shares

**Key Metrics:**
- Market Cap: {market_cap_str}
- P/E Ratio: {pe_str}
- Dividend Yield: {dividend_str}
- 52-Week Range: ${fifty_two_week_low:.2f} - ${fifty_two_week_high:.2f}

*Data from Yahoo Finance as of {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        return response.strip()
        
    except Exception as e:
        return f"Error fetching stock quote for {symbol}: {str(e)}. Please check if the symbol is valid."


@mcp.prompt("Get stock quote")
def stock_quote_prompt() -> str:
    """
    Returns a prompt template for getting stock quotes.
    """
    
    return """
    You are a financial assistant. The user wants information about a stock.
    
    Stock Symbol: {SYMBOL}
    
    Please use the get_stock_quote tool to fetch real-time data for this symbol
    and present the information in a clear, professional manner.
    """

if __name__ == "__main__":
    mcp.run()