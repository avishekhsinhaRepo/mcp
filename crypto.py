from mcp.server.fastmcp import FastMCP
import requests
mcp = FastMCP("Crypto")


@mcp.tool()
def get_crypto_price(cryptos: str, vs_currencies: str = "usd") -> str:
    '''
        Retrieves the current price of the specified cryptocurrencies.
        Args:
            cryptos (str): Comma-separated cryptocurrency names (e.g., "bitcoin,ethereum").
            vs_currencies (str): Comma-separated currencies to compare against (default: "usd").
        Returns:
            str: The current prices of the cryptocurrencies.   
    '''
    
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={cryptos}&vs_currencies={vs_currencies}"
    response = requests.get(url)
    data = response.json()

    results = []
    crypto_list = [crypto.strip() for crypto in cryptos.split(',')]
    
    for crypto in crypto_list:
        if crypto in data:
            currencies = vs_currencies.split(',')
            prices = []
            for currency in currencies:
                if currency.strip() in data[crypto]:
                    price = data[crypto][currency.strip()]
                    prices.append(f"{price} {currency.strip().upper()}")
            if prices:
                results.append(f"{crypto.upper()}: {', '.join(prices)}")
        else:
            results.append(f"Cryptocurrency '{crypto}' not found.")
    
    return "\n".join(results) if results else "No valid cryptocurrencies found."

if __name__ == "__main__":
    mcp.run()