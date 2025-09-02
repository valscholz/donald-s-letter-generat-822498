# Trump-Style Letter Composer (Parody, Non‑Impersonating)

Users want to generate entertaining, high-energy letters in the rhetorical style associated with Donald Trump for a user-provided topic, while staying compliant with platform and legal guidelines. The agent should produce original text inspired by high-level stylistic traits (e.g., cadence, hyperbole, simple superlatives) without impersonating, claiming authorship, or misleading readers. It must include clear disclaimers, avoid targeted political persuasion, and pass safety checks.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your OpenAI API key
```

## Usage

```bash
python run.py "Your input message here"
```

## Development

This agent is built using the OpenAI Agents SDK and follows canonical patterns from the official documentation.

### Files
- `agent.py` - Main agent implementation
- `run.py` - Command-line interface
- `requirements.txt` - Dependencies
- `.env.example` - Environment configuration template
