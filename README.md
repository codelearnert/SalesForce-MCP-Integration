# SalesForce-MCP-Integration

An AI-powered Salesforce CRM assistant that uses Claude (Anthropic) to let you manage your Salesforce data through natural language conversations.

## What It Does

Instead of navigating Salesforce manually, you chat with an AI assistant that understands plain English and performs CRM actions on your behalf. For example:
- *"Create a lead for John Smith at Acme Corp"*
- *"Show me all open opportunities"*
- *"Add a contact to the Microsoft account"*
- *"Update lead status to Contacted"*

## Features

- **Accounts** — View top accounts and their revenue
- **Contacts** — Add contacts to accounts, view contacts per account
- **Leads** — Create leads, view recent leads, update lead status
- **Opportunities** — Create and view open sales opportunities
- **Tasks** — Create follow-up tasks for contacts or leads
- **Search** — Search across all Salesforce records at once

## Project Structure

```
├── main.py           # Entry point — runs the chat loop
├── claudeAgent.py    # Claude AI agent with tool definitions
├── sales_force.py    # Salesforce REST API functions
├── config.py         # Loads credentials (auto-refreshes Salesforce token via CLI)
├── .env              # Your secret keys (never committed)
└── .env.example      # Template showing required environment variables
```

## Prerequisites

- Python 3.9+
- [Salesforce CLI (`sf`)](https://developer.salesforce.com/tools/salesforcecli) installed and authenticated
- An [Anthropic API key](https://console.anthropic.com/)
- A Salesforce org (Developer Edition or Sandbox works fine)

## Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/codelearnet/SalesForce-MCP-Integration.git
   cd SalesForce-MCP-Integration
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   pip install anthropic requests python-dotenv
   ```

3. **Create your `.env` file** (copy from `.env.example`)
   ```
   CLAUDE_API_KEY=your_anthropic_api_key_here
   SALESFORCE_TOKEN=your_salesforce_token_here
   SALESFORCE_BASE_URL=https://your-instance.salesforce.com/services/data/v66.0
   ```

4. **Authenticate with Salesforce CLI** (recommended — tokens are auto-refreshed)
   ```bash
   sf org login web --alias my-org
   ```

## Usage

```bash
python main.py
```

Then just type naturally:

```
=== Salesforce CRM Assistant ===
You: Show me my accounts
AI: Here are your top accounts: ...

You: Create a lead for Sarah Jones at TechCorp
AI: Done! I've created a lead for Sarah Jones at TechCorp.
```

Type `quit` to exit. All conversations are saved to `conversation_log.txt`.

## How It Works

1. `main.py` takes your input and passes it to the Claude agent
2. Claude decides which Salesforce tool to use (if any)
3. `sales_force.py` makes the actual REST API call to Salesforce
4. Claude turns the API response into a friendly reply
5. The full conversation history is maintained for context

## Environment Variables

| Variable | Description |
|---|---|
| `CLAUDE_API_KEY` | Your Anthropic API key |
| `SALESFORCE_TOKEN` | Salesforce access token (auto-refreshed via CLI) |
| `SALESFORCE_BASE_URL` | Your Salesforce instance API URL |
