# Vexa Transcription CLI

Command-line tool for managing your Vexa Transcription Gateway account.

## Installation

```bash
pip install -e .
```

Or install from source:
```bash
git clone <repo>
cd vexa-transcription-gateway-cli
pip install -e .
```

## Usage

### Register New Account

```bash
vexa-transcription register --gateway-url http://localhost:8084
```

This will:
1. Open browser for Google OAuth
2. Create your account
3. Add 13,333 free minutes ($20 worth)
4. Display your API token and balance

### Check Balance

```bash
vexa-transcription balance --token YOUR_API_TOKEN --gateway-url http://localhost:8084
```

### Purchase Minutes

```bash
vexa-transcription purchase --token YOUR_API_TOKEN --minutes 5000 --gateway-url http://localhost:8084
```

This will:
1. Create Stripe payment link
2. Open browser for payment
3. Show updated balance after payment

### Configure Default Gateway URL

```bash
vexa-transcription config set-gateway http://your-gateway-url.com
```

## Features

- ✅ Google OAuth registration
- ✅ Automatic free minutes (13,333 minutes on signup)
- ✅ Balance checking
- ✅ Purchase additional minutes
- ✅ Token management
- ✅ Beautiful terminal output with Rich

