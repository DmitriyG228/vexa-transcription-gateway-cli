# CLI Quick Start Guide

## Installation

```bash
cd /home/dima/dev/vexa-transcription-gateway-cli
pip install -e .
```

## Registration Flow

### Step 1: Run Registration Command

```bash
vexa-transcription register --gateway-url https://transcription-gateway.dev.vexa.ai
```

### Step 2: CLI Displays Link

The CLI will show you a registration link:
```
🔗 Click this link to register:
https://transcription-gateway.dev.vexa.ai/auth/google
```

### Step 3: Click Link and Complete OAuth

1. Click the link (or copy/paste into browser)
2. Sign in with Google
3. Grant permissions

### Step 4: Get Your Token

After OAuth completes, you'll see a beautiful HTML page with:
- ✅ Your API token (prominently displayed)
- ✅ Your account balance (13,333 free minutes)
- ✅ Payment link to purchase more minutes
- ✅ Copy button for the token

### Step 5: Use Your Token

```bash
# Check balance
vexa-transcription balance --token YOUR_TOKEN --gateway-url https://transcription-gateway.dev.vexa.ai

# Purchase more minutes
vexa-transcription purchase --token YOUR_TOKEN --minutes 5000 --gateway-url https://transcription-gateway.dev.vexa.ai
```

## Complete Example

```bash
# 1. Register
vexa-transcription register --gateway-url https://transcription-gateway.dev.vexa.ai
# (Click the link, complete OAuth, copy token from browser)

# 2. Check balance
vexa-transcription balance --token YOUR_TOKEN --gateway-url https://transcription-gateway.dev.vexa.ai

# 3. Purchase minutes (opens Stripe payment)
vexa-transcription purchase --token YOUR_TOKEN --minutes 5000 --gateway-url https://transcription-gateway.dev.vexa.ai
```

## What You Get

- **13,333 free minutes** ($20 worth) on registration
- **API token** for programmatic access
- **Payment link** to purchase more minutes
- **Beautiful HTML page** with all your account details

