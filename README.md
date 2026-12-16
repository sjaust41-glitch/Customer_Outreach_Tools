# Tools for a customer outreach campaign

A sales rep profiles a lead and a lead rep drafts outreach emails. Shows three kinds of tools: built-in CrewAI tools, file and directory readers, and a custom tool written by hand.

## Setup

Unzip this folder and open it in VS Code, then in the terminal:

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

Now the API key. Copy `.env.example` to a file called `.env` in this same
folder and paste your key into it:

```bash
cp .env.example .env        # Windows: copy .env.example .env
```

```
GEMINI_API_KEY=your-actual-key-here
```

Get a key at https://aistudio.google.com/apikey. It is free to start and it is
the only key this script needs.

In VS Code, press Ctrl+Shift+P, choose "Python: Select Interpreter" and pick the
one inside `venv`. Then run:

```bash
python tools_customer_outreach.py
```


```
SERPER_API_KEY=your-serper-key-here
```
