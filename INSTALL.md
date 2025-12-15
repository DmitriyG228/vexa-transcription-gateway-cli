# Installation Guide

## Install from Source

```bash
cd /home/dima/dev/vexa-transcription-gateway-cli
pip install -e .
```

## Usage

After installation, use the CLI:

```bash
# Register new account
vexa-transcription register --gateway-url http://localhost:8084

# Or if not installed as command:
python3 -m vexa_cli.main register --gateway-url http://localhost:8084
```

## Commands

### Register
```bash
vexa-transcription register [--gateway-url URL]
```
- Opens browser for Google OAuth
- Creates account with free minutes
- Displays API token and balance

### Check Balance
```bash
vexa-transcription balance --token YOUR_TOKEN [--gateway-url URL]
```
- Shows current balance and account info

### Purchase Minutes
```bash
vexa-transcription purchase --token YOUR_TOKEN [--minutes 5000] [--gateway-url URL]
```
- Creates Stripe payment link
- Opens browser for payment
- Updates balance after payment

### Check Status
```bash
vexa-transcription status [--gateway-url URL]
```
- Checks gateway health and free credit info

### Configure
```bash
# Set default gateway URL
vexa-transcription config set-gateway http://your-gateway.com

# Show config
vexa-transcription config show
```

## Example Flow

```bash
# 1. Register
vexa-transcription register --gateway-url http://localhost:8084
# (Complete OAuth in browser, get token from response)

# 2. Check balance
vexa-transcription balance --token YOUR_TOKEN --gateway-url http://localhost:8084

# 3. Purchase more minutes
vexa-transcription purchase --token YOUR_TOKEN --minutes 5000 --gateway-url http://localhost:8084
# (Complete payment in browser)

# 4. Check updated balance
vexa-transcription balance --token YOUR_TOKEN --gateway-url http://localhost:8084
```

