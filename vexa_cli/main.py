#!/usr/bin/env python3
"""
Vexa Transcription Gateway CLI
"""
import os
import sys
import webbrowser
import time
import json
from pathlib import Path
from typing import Optional
import click
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint

console = Console()

# Config file location
CONFIG_DIR = Path.home() / ".vexa-transcription"
CONFIG_FILE = CONFIG_DIR / "config.json"

def get_config():
    """Load configuration from file"""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return {}

def save_config(config):
    """Save configuration to file"""
    CONFIG_DIR.mkdir(exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)

def get_gateway_url(ctx, param, value):
    """Get gateway URL from config or parameter"""
    if value:
        return value
    config = get_config()
    return config.get("gateway_url", "http://localhost:8084")

@click.group()
@click.version_option(version="1.0.0")
def main():
    """Vexa Transcription Gateway CLI - Manage your transcription account"""
    pass

@main.command()
@click.option("--gateway-url", "-g", callback=get_gateway_url, help="Gateway URL")
def register(gateway_url):
    """Register a new account with Google OAuth"""
    console.print("\n[bold cyan]🔐 Vexa Transcription - User Registration[/bold cyan]\n")
    
    auth_url = f"{gateway_url}/auth/google"
    
    # Create a nice display with the link
    console.print("[bold yellow]📋 Registration Steps:[/bold yellow]\n")
    console.print("1. Click the link below to start Google OAuth")
    console.print("2. Sign in with your Google account")
    console.print("3. Grant permissions")
    console.print("4. After OAuth, you'll see your API token and account details\n")
    
    console.print("[bold green]🔗 Click this link to register:[/bold green]")
    console.print(f"[bold blue underline]{auth_url}[/bold blue underline]\n")
    
    console.print("[dim]After registration, you'll receive:[/dim]")
    console.print("  • Your API token (copy it!)")
    console.print("  • 13,333 free minutes ($20 worth)")
    console.print("  • Payment link to purchase more minutes\n")
    
    console.print("[bold]💡 Tip:[/bold] After OAuth completes, copy your API token from the browser page.\n")

@main.command()
@click.option("--token", "-t", required=True, help="Your API token")
@click.option("--gateway-url", "-g", callback=get_gateway_url, help="Gateway URL")
def balance(token, gateway_url):
    """Check your account balance"""
    console.print("\n[bold cyan]💰 Checking Balance...[/bold cyan]\n")
    
    try:
        response = requests.get(
            f"{gateway_url}/balance",
            headers={"X-API-Key": token},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        
        # Create table
        table = Table(title="Account Balance", show_header=True, header_style="bold magenta")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Balance (Minutes)", f"{data['balance_minutes']:.2f}")
        table.add_row("Remaining Minutes", f"{data['remaining_minutes']:.2f}")
        table.add_row("User ID", str(data['user_id']))
        table.add_row("Email", data['email'])
        table.add_row("Total Purchased", f"{data['total_purchased_minutes']:.2f}")
        table.add_row("Total Used", f"{data['total_used_minutes']:.2f}")
        
        console.print(table)
        console.print(f"\n[green]✅ Balance retrieved successfully[/green]\n")
        
    except requests.exceptions.RequestException as e:
        console.print(f"[red]❌ Error: {e}[/red]\n")
        sys.exit(1)

@main.command()
@click.option("--token", "-t", required=True, help="Your API token")
@click.option("--minutes", "-m", type=float, help="Number of minutes to purchase (optional, defaults to minimum)")
@click.option("--gateway-url", "-g", callback=get_gateway_url, help="Gateway URL")
def purchase(token, minutes, gateway_url):
    """Purchase additional transcription minutes"""
    console.print("\n[bold cyan]💳 Purchase Transcription Minutes[/bold cyan]\n")
    
    try:
        data = {}
        if minutes:
            data["requested_minutes"] = minutes
        
        response = requests.post(
            f"{gateway_url}/purchase",
            headers={"X-API-Key": token},
            data=data,
            timeout=10
        )
        response.raise_for_status()
        result = response.json()
        
        payment_url = result.get("payment_url")
        
        if payment_url:
            console.print(f"[green]✅ Payment link created![/green]\n")
            console.print(f"[yellow]Opening payment page in browser...[/yellow]\n")
            
            # Open browser
            webbrowser.open(payment_url)
            
            console.print(f"Payment URL: [blue]{payment_url}[/blue]\n")
            console.print("[dim]Complete the payment in your browser.[/dim]")
            console.print("[dim]Your balance will be updated automatically after payment.[/dim]\n")
        else:
            console.print("[red]❌ No payment URL received[/red]\n")
            
    except requests.exceptions.RequestException as e:
        console.print(f"[red]❌ Error: {e}[/red]\n")
        if hasattr(e, 'response') and e.response is not None:
            try:
                error_detail = e.response.json()
                console.print(f"[red]Details: {error_detail}[/red]\n")
            except:
                console.print(f"[red]Response: {e.response.text}[/red]\n")
        sys.exit(1)

@main.group()
def config():
    """Manage CLI configuration"""
    pass

@config.command("set-gateway")
@click.argument("url")
def set_gateway(url):
    """Set default gateway URL"""
    config = get_config()
    config["gateway_url"] = url
    save_config(config)
    console.print(f"[green]✅ Gateway URL set to: {url}[/green]\n")

@config.command("show")
def show_config():
    """Show current configuration"""
    config = get_config()
    if config:
        table = Table(title="Configuration", show_header=True)
        table.add_column("Key", style="cyan")
        table.add_column("Value", style="green")
        
        for key, value in config.items():
            table.add_row(key, str(value))
        
        console.print(table)
    else:
        console.print("[yellow]No configuration set[/yellow]\n")

@main.command()
@click.option("--gateway-url", "-g", callback=get_gateway_url, help="Gateway URL")
def status(gateway_url):
    """Check gateway service status"""
    console.print("\n[bold cyan]🔍 Gateway Status[/bold cyan]\n")
    
    try:
        response = requests.get(f"{gateway_url}/health", timeout=5)
        response.raise_for_status()
        data = response.json()
        
        status_icon = "✅" if data.get("status") == "healthy" else "⚠️"
        console.print(f"{status_icon} Status: [green]{data.get('status')}[/green]")
        console.print(f"Transcription Service: [{'green' if data.get('transcription_service_healthy') else 'yellow'}]{data.get('transcription_service_healthy')}[/]")
        console.print(f"Timestamp: {data.get('timestamp')}\n")
        
        # Get service info
        response = requests.get(f"{gateway_url}/", timeout=5)
        if response.status_code == 200:
            info = response.json()
            free_credit = info.get("free_credit", {})
            console.print(f"[cyan]Free Credit:[/cyan] ${free_credit.get('usd')} ({free_credit.get('minutes')} minutes)\n")
        
    except requests.exceptions.RequestException as e:
        console.print(f"[red]❌ Error connecting to gateway: {e}[/red]\n")
        sys.exit(1)

if __name__ == "__main__":
    main()

