import json

# 1. Input Data
RAW_AI_RESPONSE = """
{
    "status": "success",
    "data": [
        {"user_id": 101, "info": {"name": "Alice", "email": "alice@example.com"}, "active": true},
        {"user_id": 102, "info": {"name": "Bob", "email": "bob@work.com"}, "active": false},
        {"user_id": 103, "info": {"name": "Charlie", "email": "charlie@ai.io"}, "active": true}
    ]
}
"""

# 2. Logic Function
def parse_active_users(json_string):
    """Parses JSON and extracts active user contact info."""
    data_dict = json.loads(json_string)
    users = data_dict.get("data", [])

    for user in users:
        if user.get("active") is True:
            name = user["info"]["name"]
            email = user["info"]["email"]
            print(f"Name: {name} | Email: {email}")

# 3. Execution
if __name__ == "__main__":
    parse_active_users(RAW_AI_RESPONSE)