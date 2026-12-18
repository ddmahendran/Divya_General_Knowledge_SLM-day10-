# Divya's General Knowledge Assistant SLM

## Project Overview
Divya's General Knowledge Assistant is a Small Language Model (SLM) fine-tuned to answer general knowledge questions clearly and simply.

The project uses a pretrained Qwen2.5-0.5B-Instruct model and LoRA fine-tuning to customize its responses.



## Model Details
- Base Model: Qwen/Qwen2.5-0.5B-Instruct
- Model Parameters: Approximately 494 million
- Fine-tuning: LoRA
- Training Examples: 32
- Testing Examples: 8
- Training Epochs: 3
- Final Format: GGUF
- Quantization: Q4_K_M

## Project Workflow
1. Selected a pretrained language model.
2. Prepared a general knowledge question-answer dataset.
3. Split the dataset into training and testing sets.
4. Fine-tuned the model using LoRA.
5. Evaluated the fine-tuned model.
6. Merged the LoRA adapter with the base model.
7. Converted the merged model into GGUF format.
8. Quantized the model using Q4_K_M.
9. Tested the model using llama.cpp.
10. Deployed the model locally using Ollama on Windows.

## How to Run the Model

Install Ollama for Windows:
https://ollama.com/download/windows

After downloading the GGUF model, create a Modelfile containing:

```text
FROM ./Divya_General_Knowledge_SLM_Q4_K_M.gguf

PARAMETER temperature 0.7
PARAMETER num_predict 200

SYSTEM "You are Divya's General Knowledge Assistant. Answer general knowledge questions clearly, accurately and in simple language."
```

Create the Ollama model:

```bash
ollama create divya-gk -f Modelfile
```

Run the assistant:

```bash
ollama run divya-gk
```

## Model Size
- FP16 GGUF: 948.1 MB
- Q4_K_M GGUF: 379.38 MB
[Download Divya General Knowledge SLM](https://drive.google.com/file/d/1BCCJrMgsRVKqyIrVY0HcOJDdJi7WK-cA/view?usp=drivesdk)
## Model Format
- Format: GGUF
- Quantization: Q4_K_M
- Runtime: Ollama
## Evaluation
The model was evaluated using 8 held-out test questions. It produced mostly correct answers, with one partially correct answer. Further dataset expansion and evaluation are needed to improve reliability.

## Project Outcome
Successfully fine-tuned, converted, quantized, and deployed a small language model locally using Ollama.
## Running the Chatbot Interface

This project includes a browser-based chatbot interface developed using Gradio and Ollama.

### Requirements
- Python 3.12
- Ollama
- Gradio
- Requests

### Installation

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

### Run the Application

1. Download the Q4_K_M GGUF model using the Google Drive link provided above.
2. Place the model file inside the project folder.
3. Make sure Ollama is installed.
4. Create the Ollama model using the provided Modelfile:

```bash
ollama create divya-gk -f Modelfile
```

5. Start the chatbot:

```bash
python app.py
```

6. Open your browser and visit:

http://127.0.0.1:7860

### Features
- Browser-based chatbot interface.
- General knowledge question answering.
- Conversation history.
- Example questions.
- Clear conversation option.
- Powered by a fine-tuned Qwen model.

### Technologies Used
- Python
- Google Colab
- Hugging Face Transformers
- PEFT (LoRA)
- Ollama
- GGUF
- Gradio

## Author
Divyadharshini Mahendran
