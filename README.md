# NationStates™ Conflict Resolution Engine

An unofficial Streamlit application that resolves **abstract conflict scenarios** between two NationStates nations using public API data, precomputed baselines, capped nonlinear scaling, and a scenario-driven turn model.

## What this is

- A third-party adjudication engine for fictionalized NationStates conflict outcomes.
- A polished Streamlit UI with a NationStates-inspired visual language.
- A repo that you can upload to GitHub and deploy to Streamlit Community Cloud.
- A system that uses **live nation lookups** plus **daily-refreshable baseline artifacts**.

## What this is not

- Not an official NationStates product.
- Not a realistic military simulator.
- Not a battlefield, targeting, or weapons model.

## Local quick start

From the folder containing this repo:

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && streamlit run app.py
```

## Recommended local path for your Mac Downloads folder

If you unzip this repo into `~/Downloads`, use:

```bash
cd ~/Downloads/nationstates-conflict-resolution-engine && python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && streamlit run app.py
```

## Deployment

1. Push this folder to GitHub.
2. Connect the repository in Streamlit Community Cloud.
3. Set the entrypoint to `app.py`.
4. Add any secrets in Streamlit settings if you want to override defaults.

## Configuration

Default API configuration is in `src/nscre/config.py`.
The app sets an informative default User-Agent, but you should customize it before public deployment.

## Data refresh

- Live two-nation comparisons use the NationStates API.
- World and region baselines are stored in `data/generated/`.
- GitHub Actions includes a scheduled workflow for baseline refresh.

## Pages

- **Home** — project overview and engine launch.
- **Resolve Conflict** — main engine.
- **Scenarios** — scenario catalog.
- **Methodology** — transparent model design.
- **Verify Nation** — verification helper.
- **Admin Status** — runtime diagnostics.

## Testing

```bash
PYTHONPATH=src pytest
```

## License

MIT
