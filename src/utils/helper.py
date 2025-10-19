from datetime import datetime
import pandas as pd

conversation_history = []

def add_to_history(question, answer):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    conversation_history.append((question, answer, timestamp))

def format_chat_history():
    chat_log = ""
    for q, a, t in reversed(conversation_history):
        chat_log += f"🧑‍💬 **You:** {q}\n\n🤖 **AI:** {a}\n\n⏱️ _{t}_\n\n---\n"
    return chat_log

def export_history_to_csv():
    if not conversation_history:
        return None
    df = pd.DataFrame(conversation_history, columns=["Question", "Answer", "Timestamp"])
    csv_path = "conversation_history.csv"
    df.to_csv(csv_path, index=False)
    return csv_path
