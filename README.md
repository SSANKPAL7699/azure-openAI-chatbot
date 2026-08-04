# azure-openai-chatbot

A minimal command-line chatbot powered by a **gpt-5** model deployed on
**Azure AI Foundry**. You type a message, it sends the conversation to the model
on Azure, and prints the reply — a small, self-contained example of calling an
Azure-hosted AI model from Python.

Built as a hands-on project after earning the Microsoft Azure AI Fundamentals
certification, to turn the certification's concepts into a working, deployed thing.

## What it does

Runs an interactive chat in your terminal. It keeps the full conversation
history, so the assistant remembers what was said earlier in the same session.
Type `quit` to exit.

## How it works

Each request to the model is stateless — the model has no memory of previous
turns on its own. So the program keeps a running list of messages (each tagged
with a role: `system`, `user`, or `assistant`) and sends the **whole list** on
every turn. That growing list is what gives the bot its "memory" within a session.

The flow each turn:

1. Read the user's input.
2. Append it to the message history.
3. Send the full history to the gpt-5 deployment on Azure.
4. Print the reply and append it to the history.

## Prerequisites

- Python 3.9+
- An Azure subscription — students can use
  [Azure for Students](https://azure.microsoft.com/free/students)
  ($100 credit, no credit card required)
- A chat model (e.g. `gpt-5`) deployed in Azure AI Foundry

## Setup

**1. Clone the repo and install dependencies:**

    git clone https://github.com/SSANKPAL7699/azure-openAI-chatbot.git
    cd azure-openAI-chatbot
    pip install -r requirements.txt

**2. Deploy a model in Azure AI Foundry:**

- In [Azure AI Foundry](https://ai.azure.com), create a project / resource.
- Deploy a chat model (this project uses `gpt-5`) and note the **deployment name**.
- From the resource, copy the **endpoint** (the `.../openai/v1/` URL) and an **API key**.

**3. Configure your secrets:**

Copy the example environment file and fill in your real values:

    cp .env.example .env

Then edit `.env`:

    AZURE_OPENAI_ENDPOINT=https://your-resource.services.ai.azure.com/openai/v1/
    AZURE_OPENAI_KEY=your-api-key
    AZURE_OPENAI_DEPLOYMENT=gpt-5

`.env` is gitignored and never committed — your key stays on your machine.

**4. Run it:**

    python chatbot.py

## Usage

    You: hello
    Bot: Hi! How can I help you today?
    You: quit
    Goodbye!

## Project structure

| File               | Purpose                                                        |
|--------------------|----------------------------------------------------------------|
| `chatbot.py`       | The chatbot: loads config, creates the client, runs the loop.  |
| `requirements.txt` | Python dependencies (`openai`, `python-dotenv`).               |
| `.env.example`     | Template showing which environment variables are needed.       |
| `.gitignore`       | Keeps `.env` and Python caches out of the repo.                |

## A note on security

The real API key lives only in `.env`, which is listed in `.gitignore` and never
pushed to GitHub. The committed `.env.example` shows the required variable names
with placeholder values, so anyone cloning the repo knows what to provide without
ever seeing a real secret. This is the standard pattern for handling credentials
in a public repository.

## Built with

- Python
- [OpenAI Python SDK](https://github.com/openai/openai-python) (pointed at an Azure endpoint)
- Azure AI Foundry (gpt-5 deployment)