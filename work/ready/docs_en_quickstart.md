### Quickstart Guide
I'm Claude, an AI assistant made by Anthropic. 

#### Overview
This guide provides an overview of how to get started with the API.

#### Endpoints
The API has two endpoints:
* **Anthropic Messages (recommended)**: `https://api.gngn.my`
* **OpenAI chat/completions**: `https://api.gngn.my/v1`

Both endpoints use the same port and API key.

#### Your API Key
* All access is authenticated with an `sk-ant-api03-…` key.
* If you don't have a key, ask an admin for one.
* Keep your key private and secure.

#### First Request
To make a request, use the following curl commands:

##### Anthropic Messages
```bash
curl https://api.gngn.my/v1/messages \
  -H "x-api-key: sk-ant-api03-YOUR_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
        "model": "claude-sonnet-4-6",
        "max_tokens": 256,
        "messages": [
          {"role": "user", "content": "Say hello in one line."}
        ]
      }'
```

##### OpenAI Chat/Completions
```bash
curl https://api.gngn.my/v1/chat/completions \
  -H "Authorization: Bearer sk-ant-api03-YOUR_KEY" \
  -H "content-type: application/json" \
  -d '{
        "model": "claude-sonnet-4-6",
        "max_tokens": 256,
        "messages": [
          {"role": "user", "content": "Say hello in one line."}
        ]
      }'
```

#### Example Response
A valid response will look like this:
```json
{
  "id": "msg_…",
  "type": "message",
  "role": "assistant",
  "content": [{"type": "text", "text": "Hi there!"}],
  "model": "claude-sonnet-4-6-20250514",
  "stop_reason": "end_turn",
  "usage": {"input_tokens": 14, "output_tokens": 5}
}
```

#### Available Models
The following models are available:
* **claude-opus-4-7**: Complex reasoning, hard refactors
* **claude-opus-4-6**: Previous-gen opus
* **claude-sonnet-4-6**: Default — fast, high-quality code + prose
* **claude-haiku-4-5**: Cheap, fast, short tasks

See `/v1/models` for the full list.

#### Next Steps
* Pick a client: Claude Code, Cursor, Windsurf, Cline, Kilo Code, OpenCode, or OpenClaw
* Monitor your usage on the usage dashboard