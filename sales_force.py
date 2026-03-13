import requests
from config import SALESFORCE_TOKEN, SALESFORCE_BASE_URL

headers = {
    "Authorization": f"Bearer {SALESFORCE_TOKEN}",
    "Content-Type": "application/json"
}

def get_accounts():
    query = "SELECT Id, Name, AnnualRevenue FROM Account LIMIT 10"
    url = f"{SALESFORCE_BASE_URL}/query"
    params = {"q": query}
    response = requests.get(url, headers=headers, params=params)
    return response.json()

def create_lead(first_name, last_name, company):
    data = {
        "FirstName": first_name,
        "LastName": last_name,
        "Company": company
    }
    url = f"{SALESFORCE_BASE_URL}/sobjects/Lead"
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def add_contact_to_account(account_id, first_name, last_name):
    data = {
        "FirstName": first_name,
        "LastName": last_name,
        "AccountId": account_id
    }
    url = f"{SALESFORCE_BASE_URL}/sobjects/Contact"
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def get_contacts_for_account(account_id):
    query = f"SELECT Id, FirstName, LastName, Email FROM Contact WHERE AccountId = '{account_id}'"
    url = f"{SALESFORCE_BASE_URL}/query"
    params = {"q": query}
    response = requests.get(url, headers=headers, params=params)
    return response.json()

def get_leads():
    query = "SELECT Id, FirstName, LastName, Company, Status FROM Lead LIMIT 10"
    url = f"{SALESFORCE_BASE_URL}/query"
    params = {"q": query}
    response = requests.get(url, headers=headers, params=params)
    return response.json()

def update_lead(lead_id, status):
    data = {"Status": status}
    url = f"{SALESFORCE_BASE_URL}/sobjects/Lead/{lead_id}"
    response = requests.patch(url, headers=headers, json=data)
    if response.status_code == 204:
        return {"success": True, "message": f"Lead {lead_id} updated to status '{status}'"}
    return response.json()

def create_opportunity(name, account_id, stage, close_date, amount=None):
    data = {
        "Name": name,
        "AccountId": account_id,
        "StageName": stage,
        "CloseDate": close_date
    }
    if amount is not None:
        data["Amount"] = amount
    url = f"{SALESFORCE_BASE_URL}/sobjects/Opportunity"
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def get_opportunities():
    query = "SELECT Id, Name, StageName, Amount, CloseDate, Account.Name FROM Opportunity LIMIT 10"
    url = f"{SALESFORCE_BASE_URL}/query"
    params = {"q": query}
    response = requests.get(url, headers=headers, params=params)
    return response.json()

def create_task(subject, who_id, due_date, description=None):
    data = {
        "Subject": subject,
        "WhoId": who_id,
        "ActivityDate": due_date
    }
    if description:
        data["Description"] = description
    url = f"{SALESFORCE_BASE_URL}/sobjects/Task"
    response = requests.post(url, headers=headers, json=data)
    return response.json()

def search_records(search_term):
    query = f"FIND {{{search_term}}} IN ALL FIELDS RETURNING Account(Id, Name), Contact(Id, FirstName, LastName), Lead(Id, FirstName, LastName, Company)"
    url = f"{SALESFORCE_BASE_URL}/search"
    params = {"q": query}
    response = requests.get(url, headers=headers, params=params)
    return response.json()

