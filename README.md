# sidehop-hermes-plugin

A [Hermes Agent](https://github.com/NousResearch/hermes-agent) model-provider plugin for [Sidehop](https://sidehop.com/).

Hermes runs its own agent loop against Sidehop's OpenAI-compatible API at `https://api.sidehop.com/v1`, with GLM, DeepSeek, Kimi, MiniMax, Qwen, Gemma, GPT OSS and uncensored (abliterated) models on one key. Model prices are on [sidehop.com/models](https://sidehop.com/models/) and [sidehop.com/pricing](https://sidehop.com/pricing/); API docs are at [sidehop.com/docs](https://sidehop.com/docs/).

## Setup

```bash
hermes plugins install sidehop-provider && export SIDEHOP_API_KEY=<your key> && hermes chat --provider sidehop -m glm-5.3
```

Create the key at [sidehop.com/dashboard/keys](https://sidehop.com/dashboard/keys/) after [signing up](https://sidehop.com/signup/). Put it in `~/.hermes/.env` to keep it; the installer also asks for it.

Before the catalog entry is merged, install from GitHub instead:

```bash
hermes plugins install SidehopAI/sidehop-hermes-plugin/model-providers/sidehop
```

Then `hermes model` and pick **Sidehop**.

## What it does

| | |
|---|---|
| Provider id | `sidehop` |
| Base URL | `https://api.sidehop.com/v1` (override with `SIDEHOP_BASE_URL`) |
| Auth | `SIDEHOP_API_KEY`, sent as `Authorization: Bearer` |
| Model list | live from `GET https://api.sidehop.com/v1/models` (public); if that fails, the fallback list below |
| Default model | `glm-5.3` (auxiliary model: `gpt-oss-20b`) |

Fallback models: `glm-5.3`, `deepseek-v4.1-flash`, `deepseek-v4-pro`, `kimi-k3.1-pro`, `minimax-m3.1-flash`, `gpt-oss-120b`, `gpt-oss-20b`, `deepseek-v4.1-flash-uncensored`, `kimi-k3.1-pro-abliterated`.

The live list leaves out the models an agent cannot drive: `jev-1.14` (served on `/v1/decisions`, not chat completions), the models whose `/v1/models` entry reports no tool calling (`gemma-4-26b-a4b-uncensored`, `venice-uncensored-1.2`, `venice-uncensored-role-play`), and the models that support only automatic tool choice (`glm-5.4`, `qwen3.6-plus-uncensored`, `glm-4.7-flash-heretic`).

The plugin registers one provider profile and nothing else: no tools, hooks, middleware or extra dependencies. Prompts, tool schemas and the key go to Sidehop.

## Check it

```bash
hermes plugins validate --install-deps model-providers/sidehop
```

## License

MIT.
