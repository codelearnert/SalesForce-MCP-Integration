import anthropic
from config import CLAUDE_API_KEY
from sales_force import (
    add_contact_to_account, get_accounts, create_lead, get_contacts_for_account,
    get_leads, update_lead, create_opportunity, get_opportunities, create_task, search_records
)

client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

# this tells claude what it is and how to behave
SYSTEM_PROMPT = "You are a Salesforce CRM assistant. Help users manage accounts, contacts, leads, opportunities, and tasks. Be friendly and easy to understand."

# these are the tools claude can use
tools = [
    {
        "name": "get_accounts",
        "description": "Get top Salesforce accounts",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "create_lead",
        "description": "Create a new Salesforce lead",
        "input_schema": {
            "type": "object",
            "properties": {
                "first_name": {"type": "string", "description": "First name of the lead"},
                "last_name": {"type": "string", "description": "Last name of the lead"},
                "company": {"type": "string", "description": "Company name of the lead"}
            },
            "required": ["first_name", "last_name", "company"]
        }
    },
    {
        "name": "add_contact_to_account",
        "description": "Add a contact to a Salesforce account",
        "input_schema": {
            "type": "object",
            "properties": {
                "account_id": {"type": "string", "description": "ID of the Salesforce account"},
                "first_name": {"type": "string", "description": "First name of the contact"},
                "last_name": {"type": "string", "description": "Last name of the contact"}
            },
            "required": ["account_id", "first_name", "last_name"]
        }
    },
    {
        "name": "get_contacts_for_account",
        "description": "Get contacts for a specific Salesforce account",
        "input_schema": {
            "type": "object",
            "properties": {
                "account_id": {"type": "string", "description": "ID of the Salesforce account"}
            },
            "required": ["account_id"]
        }
    },
    {
        "name": "get_leads",
        "description": "Get recent Salesforce leads",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "update_lead",
        "description": "Update the status of a Salesforce lead",
        "input_schema": {
            "type": "object",
            "properties": {
                "lead_id": {"type": "string", "description": "ID of the lead to update"},
                "status": {"type": "string", "description": "New status (e.g. Open, Contacted, Qualified, Unqualified)"}
            },
            "required": ["lead_id", "status"]
        }
    },
    {
        "name": "create_opportunity",
        "description": "Create a new sales opportunity linked to an account",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Name of the opportunity"},
                "account_id": {"type": "string", "description": "ID of the related account"},
                "stage": {"type": "string", "description": "Sales stage (e.g. Prospecting, Proposal/Price Quote, Closed Won)"},
                "close_date": {"type": "string", "description": "Expected close date in YYYY-MM-DD format"},
                "amount": {"type": "number", "description": "Deal amount in dollars (optional)"}
            },
            "required": ["name", "account_id", "stage", "close_date"]
        }
    },
    {
        "name": "get_opportunities",
        "description": "Get open sales opportunities",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "create_task",
        "description": "Create a follow-up task for a contact or lead",
        "input_schema": {
            "type": "object",
            "properties": {
                "subject": {"type": "string", "description": "Subject/title of the task"},
                "who_id": {"type": "string", "description": "ID of the contact or lead"},
                "due_date": {"type": "string", "description": "Due date in YYYY-MM-DD format"},
                "description": {"type": "string", "description": "Optional description of the task"}
            },
            "required": ["subject", "who_id", "due_date"]
        }
    },
    {
        "name": "search_records",
        "description": "Search across all Salesforce records (accounts, contacts, leads)",
        "input_schema": {
            "type": "object",
            "properties": {
                "search_term": {"type": "string", "description": "Term to search for"}
            },
            "required": ["search_term"]
        }
    }
]

def run_tool(tool_name, tool_input):
    # figure out which tool claude wants to use and call it
    if tool_name == "get_accounts":
        return get_accounts()
    elif tool_name == "create_lead":
        return create_lead(tool_input["first_name"], tool_input["last_name"], tool_input["company"])
    elif tool_name == "add_contact_to_account":
        return add_contact_to_account(tool_input["account_id"], tool_input["first_name"], tool_input["last_name"])
    elif tool_name == "get_contacts_for_account":
        return get_contacts_for_account(tool_input["account_id"])
    elif tool_name == "get_leads":
        return get_leads()
    elif tool_name == "update_lead":
        return update_lead(tool_input["lead_id"], tool_input["status"])
    elif tool_name == "create_opportunity":
        return create_opportunity(tool_input["name"], tool_input["account_id"], tool_input["stage"], tool_input["close_date"], tool_input.get("amount"))
    elif tool_name == "get_opportunities":
        return get_opportunities()
    elif tool_name == "create_task":
        return create_task(tool_input["subject"], tool_input["who_id"], tool_input["due_date"], tool_input.get("description"))
    elif tool_name == "search_records":
        return search_records(tool_input["search_term"])

def run_agent(user_input, conversation_history):
    # add the user message to the history
    conversation_history.append({"role": "user", "content": user_input})

    while True:
        # send the conversation to claude
        response = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            messages=conversation_history,
            tools=tools
        )

        # if claude is done talking, return the reply
        if response.stop_reason == "end_turn":
            reply = response.content[0].text
            conversation_history.append({"role": "assistant", "content": reply})
            return reply

        # claude wants to use a tool, so run it and send the result back
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(result)
                })

        conversation_history.append({"role": "assistant", "content": response.content})
        conversation_history.append({"role": "user", "content": tool_results})