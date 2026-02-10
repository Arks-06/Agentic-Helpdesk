import sqlite3
import json

## 1. The Database Setup
def setup_ticket_db():
    conn = sqlite3.connect('tickets.db')
    cursor = conn.cursor()

    cursor.execute('''
            CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_issue TEXT,
            tier TEXT,
            priority TEXT,
            status TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print(">>> Ticket database initialized.")

## 2. The Tool Function
def create_ticket(user_issue:str, manager_name: str, tier: str, priority: str="Normal")-> str:
    """ 
    Creates an IT Support ticket in the database.
    
    Args: 
    user_issue(str): The description of the problem (e.g., "Broken Screen").
        tier (str): The support tier required (e.g., "Tier 1", "Tier 2").
        priority (str): Urgency level. Defaults to "Normal".
        
    Returns:
        str: A JSON string confirming the ticket ID and status.
    """

    if not manager_name or manager_name == "unknown":
        return json.dumps({"status": "error", "message": "Missing Manager Name. Ticket cannot be created."})

    try:
        conn = sqlite3.connect('tickets.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tickets (user_issue, tier, priority, status) VALUES (?, ?, ?, ?)",
            (f"{user_issue} (Manager: {manager_name})", tier, priority, "Open")
        )
        ticket_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return json.dumps({"status": "success", "ticket_id": ticket_id, "message": f"Ticket #{ticket_id} created for {tier} support. Approver: {manager_name}"})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})
    
## 3. Ticket Status
def get_ticket_status(ticket_id: int) -> str:
    """Retrieves the status of a specific ticket

    Args: 
        ticket_id (int): The ID of the ticket to check.
    """
    try: 
        conn = sqlite3.connect('tickets.db')
        cursor = conn.cursor()
        cursor.execute("SELECT status, priority, user_issue FROM tickets WHERE id=?", (ticket_id,))
        result = cursor.fetchone()
        conn.close()

        if result:
            return json.dumps({
                "ticket_id": ticket_id,
                "status": result[0],
                "priority": result[1],
                "issue": result[2]
            })
        else:
            return json.dumps({"error": "Ticket ID not found."})
        
    except Exception as e:
        return json.dumps({"error": str(e)})

## 4. Initialize the DB when the file is run
if __name__ == "__main__":
    setup_ticket_db()

    print(create_ticket("Test broken screen", "John", "Tier 2", "High"))