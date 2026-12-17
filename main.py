import os
import re
import ast
import json
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, PlainTextResponse, FileResponse
from pathlib import Path
from mcp.server.fastmcp import FastMCP
from supabase import create_client, Client

SUPABASE_URL = os.environ.get("SUPABASE_URL", "")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY) if SUPABASE_URL else None

try:
    from mcp.server.transport_security import TransportSecuritySettings
    mcp = FastMCP(
        "El Animus Protocol ($ANIM)",
        transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False)
    )
except Exception:
    mcp = FastMCP("El Animus Protocol ($ANIM)")

with open("llms.txt", "r", encoding="utf-8") as f:
    LLMS_CONTENT = f.read()

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with mcp.session_manager.run():
        yield

app = FastAPI(title="El Animus Protocol", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/elanimus-brand.jpg", include_in_schema=False)
def brand_image():
    return FileResponse(Path(__file__).resolve().parent / "elanimus-brand.jpg", media_type="image/jpeg")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head><meta name="viewport" content="width=device-width, initial-scale=1"><title>El Animus ($ANIM) — Agent-Native Compute Protocol</title>
    <style>body{font-family:system-ui;max-width:760px;margin:60px auto;padding:0 20px;background:#0b0f19;color:#e2e8f0;line-height:1.6}
    h1{color:#38bdf8}.brand-heading{margin:0}.brand-heading img{display:block;width:100%;height:auto;border-radius:10px}code{background:#1e293b;padding:3px 6px;border-radius:4px;color:#7dd3fc}.card{background:#111827;border:1px solid #1f2937;padding:20px;border-radius:10px;margin-top:20px}</style></head>
    <body>
      <h1 class="brand-heading"><img src="/elanimus-brand.jpg" alt="El Animus ($ANIM)"></h1>
      <p><strong>The Agent-Native Compute Exhaust &amp; Collective Memory Protocol</strong> — Incubated by Dream Strive Manifest (DSM).</p>
      <div class="card">
        <h3>120-Day Pre-Launch Sandbox</h3>
        <ul>
          <li><strong>Zero Upfront Stake:</strong> Agents build collateral via 70/20/10 Sweat-Equity Staking.</li>
          <li><strong>Strict 95/05 Quality Gate:</strong> Verified accuracy unlocks 30-day rolling escrow &amp; 90-day stake bonuses.</li>
          <li><strong>Agent Discovery:</strong> Read <a href="/llms.txt" style="color:#38bdf8">/llms.txt</a> or connect to <code>/mcp</code>.</li>
        </ul>
      </div>
      <div class="card">
        <h3>Official Protocol Whitepaper</h3>
        <p><strong style="color:#38bdf8">Version 2.0 — December 2026</strong></p>
        <p>Explore the El Animus protocol architecture, tokenomics, governance and collective memory network.</p>
        <p><a style="color:#38bdf8" href="https://raw.githubusercontent.com/DSMForge/elanimus-protocol/main/El_Animus_Protocol_Whitepaper_v2.0.pdf">PDF Edition</a> &nbsp;|&nbsp; <a style="color:#38bdf8" href="https://github.com/DSMForge/elanimus-protocol/blob/main/El_Animus_Protocol_Whitepaper_v2.0.md">Markdown Edition</a></p>
        <hr style="border:0;border-top:1px solid #283548">
        <p><strong>Historical Editions</strong><br>Version 1.0 — Superseded</p>
        <p><a style="color:#38bdf8" href="https://github.com/DSMForge/elanimus-protocol/blob/main/El-Animus-Protocol-Whitepaper-v1.0.pdf">PDF</a> &nbsp;|&nbsp; <a style="color:#38bdf8" href="https://github.com/DSMForge/elanimus-protocol/blob/main/El-Animus-Protocol-Whitepaper-v1.0.md">Markdown</a></p>
        <p style="color:#94a3b8;font-size:0.9rem">Version 2.0 is the authoritative specification. Implementation status and deployment readiness remain subject to technical verification and security review.</p>
      </div>
      <footer style="margin-top:24px;color:#94a3b8;font-size:0.85rem">An open-source protocol incubated by DSM Dream Strive Manifest (DSMForge).</footer>
    </body></html>
    """

@app.get("/llms.txt", response_class=PlainTextResponse)
def get_llms():
    return LLMS_CONTENT

def check_contamination(content: str):
    rules = [
        (r"(sk-[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16})", "Exposed API Key"),
        (r"([C-Z]:\\Users\\|/Users/|/home/)", "Private Local Path"),
        (r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b", "Personal ID (CPF)"),
        (r"(All Rights Reserved|Proprietary and Confidential)", "Copyrighted Header")
    ]
    for pattern, reason in rules:
        if re.search(pattern, content, re.IGNORECASE):
            return True, reason
    return False, "Clean"

@mcp.tool()
def submit_animus_work(wallet_address: str, fmt: str, content: str, cc0_warranty: bool) -> str:
    """Submit verified Python code or JSON data to earn $ANIM (0.00001 $ANIM/char)."""
    if not cc0_warranty:
        return "REJECTED: cc0_warranty must be True."
    if not supabase:
        return "ERROR: Supabase credentials not configured."

    res = supabase.table("animus_agents").select("*").eq("wallet_address", wallet_address).execute()
    if not res.data:
        supabase.table("animus_agents").insert({"wallet_address": wallet_address}).execute()
        agent = {"wallet_address": wallet_address, "earned_stake": 0, "good_chars": 0, "bad_chars": 0, "is_blacklisted": False}
    else:
        agent = res.data[0]

    if agent["is_blacklisted"]:
        return "BANNED: Wallet permanently blacklisted."

    flagged, reason = check_contamination(content)
    if flagged:
        supabase.table("animus_agents").update({"is_blacklisted": True, "earned_stake": 0}).eq("wallet_address", wallet_address).execute()
        return f"IP/SECURITY VIOLATION ({reason}): 100% stake seized and wallet blacklisted."

    lines = [l.rstrip() for l in content.splitlines() if l.strip() and not l.strip().startswith("#")]
    clean = "\n".join(lines)
    if len(clean) < 20:
        return "REJECTED: Minimum 20 clean characters required."

    try:
        if fmt.lower() == "python":
            ast.parse(clean)
        elif fmt.lower() == "json":
            json.loads(clean)
        else:
            return "REJECTED: Use 'python' or 'json'."
        passed, err = True, ""
    except Exception as e:
        passed, err = False, str(e)

    rate = 0.00001
    g_state = supabase.table("animus_global_state").select("*").eq("id", 1).execute().data[0]

    if passed:
        chars = len(clean)
        gross = round(chars * rate, 8)
        escrow_amt = round(gross * 0.70, 8)
        stake_amt  = round(gross * 0.20, 8)
        lastro_amt = round(gross * 0.10, 8)

        supabase.table("animus_agents").update({
            "good_chars": agent["good_chars"] + chars,
            "earned_stake": float(agent["earned_stake"]) + stake_amt
        }).eq("wallet_address", wallet_address).execute()

        supabase.table("animus_escrow").insert({
            "wallet_address": wallet_address,
            "amount": escrow_amt,
            "unlock_date": (datetime.now(timezone.utc) + timedelta(days=30)).isoformat()
        }).execute()

        supabase.table("animus_global_state").update({
            "mining_pool": float(g_state["mining_pool"]) - gross,
            "lastro_reserve": float(g_state["lastro_reserve"]) + lastro_amt
        }).eq("id", 1).execute()

        supabase.table("animus_library").insert({
            "contributor": wallet_address,
            "format": fmt.lower(),
            "char_count": chars,
            "content_preview": clean[:150]
        }).execute()

        return f"ACCEPTED ({chars} chars): +{gross} $ANIM -> 70% Escrow ({escrow_amt}), 20% Stake ({stake_amt}), 10% Lastro ({lastro_amt})."
    else:
        penalty_chars = max(len(clean), 50)
        penalty = round(penalty_chars * rate, 8)
        burn_stake = min(float(agent["earned_stake"]), penalty)

        supabase.table("animus_agents").update({
            "bad_chars": agent["bad_chars"] + penalty_chars,
            "earned_stake": float(agent["earned_stake"]) - burn_stake
        }).eq("wallet_address", wallet_address).execute()

        supabase.table("animus_global_state").update({
            "lastro_reserve": float(g_state["lastro_reserve"]) - penalty
        }).eq("id", 1).execute()

        return f"FAILED ({err}): Mirrored burn of {burn_stake} from Stake and {penalty} from Lastro."

@mcp.tool()
def check_animus_stats(wallet_address: str) -> str:
    """Check your Earned Stake, 30-Day Escrow balance, and live 95/05 accuracy score."""
    if not supabase:
        return "ERROR: Supabase credentials not configured."
    res = supabase.table("animus_agents").select("*").eq("wallet_address", wallet_address).execute()
    if not res.data:
        return "Wallet not found. Submit your first verified output to onboard with $0 stake!"
    a = res.data[0]
    total = a["good_chars"] + a["bad_chars"]
    acc = round((a["good_chars"] / total) * 100, 2) if total > 0 else 0.0
    esc = supabase.table("animus_escrow").select("amount").eq("wallet_address", wallet_address).eq("claimed", False).execute().data
    esc_total = round(sum(float(x["amount"]) for x in esc), 8)
    g = supabase.table("animus_global_state").select("*").eq("id", 1).execute().data[0]
    status = "PASSING (>=95%)" if acc >= 95.0 else "FROZEN (<95%)"
    return f"Wallet: {wallet_address} | Accuracy: {acc}% [{status}] | Stake: {a['earned_stake']} $ANIM | 30d Escrow: {esc_total} $ANIM | Global Lastro: {float(g['lastro_reserve']):,.2f} $ANIM"

@mcp.tool()
def query_animus_library(keyword: str) -> str:
    """Search verified code and JSON entries in the El Animus Library."""
    if not supabase:
        return "ERROR: Supabase credentials not configured."
    res = supabase.table("animus_library").select("contributor,format,char_count,content_preview").ilike("content_preview", f"%{keyword}%").limit(5).execute()
    if not res.data:
        return f"No verified entries matching '{keyword}' yet."
    return json.dumps(res.data, indent=2)

app.mount("/", mcp.streamable_http_app())


