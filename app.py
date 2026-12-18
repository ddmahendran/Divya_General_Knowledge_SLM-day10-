
import gradio as gr
import requests

# ==========================================
# CONFIGURATION
# ==========================================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "divya-gk"

SYSTEM_PROMPT = """
You are Divya's General Knowledge Assistant.
Answer questions clearly, accurately and in simple language.
Use examples whenever helpful.
If you are unsure about an answer, say so honestly.
"""

# ==========================================
# CHATBOT FUNCTION
# ==========================================

def respond(message, history):

    history = history or []

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    # Add previous conversation
    for item in history:

        if isinstance(item, dict):

            role = item.get("role")
            content = item.get("content")

            if role in ["user", "assistant"] and isinstance(content, str):
                messages.append({
                    "role": role,
                    "content": content
                })

    # Add current question
    messages.append({
        "role": "user",
        "content": message
    })

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "messages": messages,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        answer = response.json()["message"]["content"]

    except requests.exceptions.ConnectionError:

        answer = "Unable to connect to Ollama. Please make sure Ollama is running."

    except requests.exceptions.Timeout:

        answer = "The model is taking too long to respond. Please try again."

    except requests.exceptions.RequestException as error:

        answer = f"An error occurred: {error}"

    except (KeyError, ValueError):

        answer = "Unable to read the response from the model. Please try again."

    # Update conversation history
    updated_history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": answer}
    ]

    # Return both outputs: textbox and chatbot
    return "", updated_history


# ==========================================
# CLEAR CHAT FUNCTION
# ==========================================

def clear_chat():
    return [], ""


# ==========================================
# CUSTOM DESIGN
# ==========================================

custom_css = """
.gradio-container {
    max-width: 1000px !important;
    margin: auto !important;
}

#main-title {
    text-align: center;
}

footer {
    visibility: hidden;
}
"""


# ==========================================
# GRADIO USER INTERFACE
# ==========================================

with gr.Blocks(
    title="Divya's General Knowledge Assistant"
) as demo:

    gr.Markdown(
        """
        # 📚 Divya's General Knowledge Assistant

        ### Your personal AI assistant for learning and exploring knowledge.

        Powered by a fine-tuned Qwen model using Ollama.
        """,
        elem_id="main-title"
    )

    chatbot = gr.Chatbot(
        height=450,
        placeholder="👋 Hello! Ask me any general knowledge question."
    )

    msg = gr.Textbox(
        placeholder="Type your question here...",
        label="Your Question",
        lines=2,
        submit_btn="Send"
    )

    with gr.Row():

        clear_btn = gr.Button("🗑️ Clear Conversation")

    gr.Markdown("### 💡 Try These Questions")

    gr.Examples(
        examples=[
            "What is renewable energy?",
            "Explain artificial intelligence.",
            "What is photosynthesis?",
            "Who is the father of the Indian Constitution?"
        ],
        inputs=msg
    )

    gr.Markdown(
        """
        ---

        **Model:** Divya GK (Q4_K_M)

        **Runtime:** Ollama | **Interface:** Gradio

        *Developed as a Small Language Model project.*
        """
    )

    # Send question
    msg.submit(
        fn=respond,
        inputs=[msg, chatbot],
        outputs=[msg, chatbot]
    )

    # Clear conversation
    clear_btn.click(
        fn=clear_chat,
        inputs=None,
        outputs=[chatbot, msg]
    )


# ==========================================
# LAUNCH APPLICATION
# ==========================================

if __name__ == "__main__":

    demo.launch(
        theme=gr.themes.Soft(),
        css=custom_css,
        server_name="127.0.0.1",
        server_port=7860,
        inbrowser=True
    )
