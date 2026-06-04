from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# =========================
# AI TRADING ENGINE (ALL-IN-ONE)
# =========================

def analyze_market(symbol):

    symbol = symbol.upper()

    analysis = {
        "asset": symbol,
        "bias": "WAIT",
        "confidence": 50,
        "structure": "Neutral",
        "liquidity": "Unknown",
        "session": "Unknown",
        "volatility": "Normal",
        "fundamentals": "Neutral USD environment",
        "sentiment": "Neutral risk sentiment",
        "cot_bias": "No COT data",
        "geopolitics": "No major impact detected",
        "reasons": []
    }

    # =========================
    # GOLD (XAUUSD)
    # =========================
    if symbol == "XAUUSD":

        analysis.update({
            "asset": "Gold (XAUUSD)",
            "bias": "BUY",
            "confidence": 88,
            "structure": "Bullish - Higher Highs & Higher Lows",
            "liquidity": "Sell-side liquidity swept below Asian low",
            "session": "London + NY overlap (high volatility)",
            "volatility": "High",
            "fundamentals": "USD weakening, inflation hedge demand",
            "sentiment": "Risk-off environment supports gold",
            "cot_bias": "Commercials net long increasing (bullish)",
            "geopolitics": "Global uncertainty supports safe haven demand",
            "reasons": [
                "Bullish market structure confirmed",
                "Liquidity sweep completed below Asian session",
                "Institutional accumulation detected",
                "High volatility session active (London/NY)",
                "Safe haven demand increasing due to geopolitical risk"
            ]
        })

    # =========================
    # EURUSD
    # =========================
    elif symbol == "EURUSD":

        analysis.update({
            "asset": "EURUSD",
            "bias": "SELL",
            "confidence": 74,
            "structure": "Bearish - Lower Highs & Lower Lows",
            "liquidity": "Buy-side liquidity already taken",
            "session": "London distribution phase",
            "volatility": "Moderate",
            "fundamentals": "USD strength dominant",
            "sentiment": "Risk-off favors USD",
            "cot_bias": "Speculators net short EUR increasing",
            "geopolitics": "Eurozone pressure from global uncertainty",
            "reasons": [
                "Bearish structure continuation",
                "Dollar strength dominating market flow",
                "Liquidity already collected above highs",
                "Weak bullish momentum in EUR",
                "Institutional flow favors USD"
            ]
        })

    # =========================
    # BTC (OPTIONAL CRYPTO)
    # =========================
    elif symbol == "BTCUSD":

        analysis.update({
            "asset": "Bitcoin (BTCUSD)",
            "bias": "WAIT",
            "confidence": 60,
            "structure": "Range-bound",
            "liquidity": "Both sides being hunted",
            "session": "Global 24/7 market",
            "volatility": "Very High",
            "fundamentals": "Mixed institutional flows",
            "sentiment": "Risk-on but unstable",
            "cot_bias": "No reliable COT for crypto",
            "geopolitics": "Indirect impact via USD strength",
            "reasons": [
                "Market is ranging with no clear structure",
                "Liquidity being accumulated both sides",
                "High volatility requires caution",
                "No institutional directional confirmation"
            ]
        })

    # =========================
    # DEFAULT CASE
    # =========================
    else:
        analysis["reasons"] = [
            "No predefined model for this asset yet",
            "Waiting for data mapping",
            "Add structure rules for this symbol"
        ]

    return analysis


# =========================
# ROUTES
# =========================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.json
    symbol = data.get("symbol", "")

    result = analyze_market(symbol)

    return jsonify(result)


# =========================
# RUN (RENDER SAFE)
# =========================

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
