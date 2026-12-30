# DIVINE V12 backend starter

This is a **safe connectivity starter**, not a live Angel One trading backend. It exposes a health check and intentionally returns HTTP 503 for market radar. It does not collect credentials or place orders.

## Deploy from iPhone
1. Create a **private** GitHub repository and upload `app.py`, `requirements.txt`, `.gitignore` and this README (extract ZIP using iPhone Files first).
2. In Render, New > Web Service, connect the repository.
3. Language: Python 3; Build: `pip install -r requirements.txt`; Start: `gunicorn app:app --bind 0.0.0.0:$PORT`.
4. Open `https://YOUR-SERVICE.onrender.com/health`. Expect `status: ok`, `broker_connected: false`.
5. In DIVINE V12 Broker Connect, enter your actual HTTPS service URL and press Test Backend.

## Important
- **Do not** add API key, client ID, PIN, password, TOTP secret or session tokens to GitHub or the HTML file.
- The `/health` endpoint is publicly accessible and only confirms backend reachability.
- Live quotes, authentication, historical candles, orders, positions and streaming are **not implemented**.
- Before adding broker access, verify Angel One requirements for static IP/allowlisting, session authentication, market-data permissions and exchange licensing. Add server-side authentication and access control before exposing private endpoints.
- Free Render services can sleep; do not rely on them for continuous trading.
