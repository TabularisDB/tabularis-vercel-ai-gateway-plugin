# Vercel AI Gateway assistant for Tabularis

<img src="icon.svg" width="64" alt="Vercel AI Gateway" />

A declarative `ai-assistant` package for [Vercel AI Gateway](https://vercel.com/docs/ai-gateway). One gateway key gives the Tabularis AI features access to models from many providers. The package contains JSON and an icon; Tabularis owns HTTP, credentials, proxy routing and prompt construction. No plugin code executes inside the application.

Requires **Tabularis 0.33.0 or newer**.

![A generated SQL query and its result in Tabularis](https://raw.githubusercontent.com/TabularisDB/tabularis-vercel-ai-gateway-plugin/main/screenshots/generated-sql.png)

## Install and configure

1. In Vercel, open **AI Gateway → API Keys** and create a key. The team needs a payment card or paid credit: without one the gateway answers every generation with HTTP 403, including free models.
2. In Tabularis, open **Settings → AI → Available providers → Vercel AI Gateway → Install and use**.
3. Enter the key, or set `AI_GATEWAY_API_KEY` in the environment running Tabularis.
4. Choose a **Default Model**. The package never picks one for you, because every model has its own price.

## Models

The list comes from the public `GET /v1/models` catalogue and is cached for one day; **Refresh Models** reloads it. Two filters apply:

- `type` must be `language`, which leaves out image, video, speech, embedding and other non-text models.
- `supported_specifications` must contain `v3`. The `-batch` variants only list `v4`, and the chat endpoint does not serve them.

Model IDs keep their creator prefix, such as `anthropic/claude-haiku-5.5` or `openai/gpt-4o-mini`.

## Requests

Generation calls `POST https://ai-gateway.vercel.sh/v1/chat/completions` with the key as a bearer token and reads `/choices/0/message/content`. No `temperature` is sent, because some models do not support it. The package uses nonstreaming text generation; it does not provide OIDC tokens, multimodal uploads, tools or streaming.

| Error | Likely cause |
| --- | --- |
| HTTP 401 | The key is wrong, expired or deleted |
| HTTP 403 | The Vercel team has no payment card or paid credit |
| HTTP 404 | The model is not served by the chat endpoint |

API references: [chat completions](https://vercel.com/docs/ai-gateway/sdks-and-apis/openai-chat-completions), [authentication](https://vercel.com/docs/ai-gateway/authentication-and-byok).

## Package

```sh
python3 build.py --output dist
python3 -m pip install jsonschema
unzip -p dist/*.zip .tabularium > packaged.json
python3 -m jsonschema -i packaged.json manifest.schema.json
```

The ZIP root contains `.tabularium`, `icon.svg`, `README.md` and `LICENSE`. `build.py` drops `screenshots` and `tags` from the packaged manifest: they belong to the registry listing, and Tabularis rejects them. Publish the ZIP plus the standalone `.tabularium`; register the ZIP as the `universal` asset in Tabularium. The tag must match the manifest version. Never put API keys in this repository or a package.

Vercel and the Vercel logo are trademarks of Vercel Inc.; this community integration is not endorsed by Vercel.
