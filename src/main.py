from src.ui.layout import launch_chat_ui

if __name__ == "__main__":
    app = launch_chat_ui()
    app.launch(server_name="127.0.0.1", server_port=7860)
