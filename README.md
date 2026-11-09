# BusArrivalBot

Telegram Bot to get bus arrival timings in Singapore

Try it out at @BusArrivalBot

## Setup instructions

This project manages its dependencies using `uv`

[Install it first](https://docs.astral.sh/uv/getting-started/installation/) before proceeding

### Environment values

Create a file `.env` containing the keys from `.env.example`

You will need a bot token from `@BotFather` to host your own instance of the bot

### Init database

```shell
uv run src/storage/initialize.py
```

### Setup

```shell
# install dependencies in `pyproject.toml`
uv sync
# install pre-commit hook
uv run pre-commit install
```

### Start bot

Run an instance of the bot

```shell
uv run src/bot.py
```

### Development mode

When developing locally

1. Run the scripts to save the datasets on the disk as `bus_routes.json` and `bus_stops.json`

```bash
# commands to be run from the project root
uv run python -m src.scripts.fetch_stops
PYTHONPATH=src uv run python scripts/fetch_stops.py
PYTHONPATH=src uv run python scripts/fetch_routes.py
```

2. Set `DEVELOPMENT_MODE=True` in the `.env` file.

This loads the bus_routes and bus_stops from the disk, so that the API fetch for all the stops and routes does not happen each time the application is restarted

An empty database will be created in memory which is discarded once the bot is stopped

## Linting, formatting and typechecking

```bash
uv run ruff check
uv run ruff format
uv run ty check
```

## Testing

```bash
uv run pytest
```

## Building and running with Docker

```bash
docker build --rm -f Dockerfile -t bus-arrival-bot:X.Y.Z .
# remember to set DEVELOPMENT_MODE to False
docker run --name bus-arrival-bot --env-file .env --rm bus-arrival-bot:X.Y.Z
```

## Preparing release

1. Bump the version on `pyproject.toml` and `uv.lock` file

```bash
uv version X.Y.Z
```

2. Update version number in `utils/constants.py`

3. Tag commit with version

```bash
git tag vX.Y.Z
git push origin vX.Y.Z
```

## Milestones

### Milestone 1 (done)

- [x] Search for busses by location and bus stop code
- [x] Host bot on server

### Milestone 2 (done)

- [x] Rate limiting (done)
- [x] Refresh button (done)

### Milestone 3

- [x] Search for bus stop
- [x] Bus route info

### Milestone 4

- [x] Generalise reply handler
- [x] Scheduler for updating stops and routes

### Milestone 5

- [x] Dockerfile
- [x] formatter and linter configuration

### Milestone 6

- [x] Save stops as favourites
- [x] Handle memory leak from cache implementation
- [x] Integrate pytest framework

### Milestone 7

- [x] Refactor into modules by functional responsbility

### Milestone 8

- [x] [Precommit hooks](https://docs.astral.sh/uv/guides/integration/pre-commit/)
- [x] CI/CD

### Milestone 9

- [x] [Feature] Paginate search query
- [x] [Feature] View bus arrival order
- [x] [Chore] Refactor composed pure DI functions to classes (bus route and bus stop adapters)
- [x] [Chore] Convert unit_tests to pytest, use fixtures

### Milestone 10

- [x] [Chore] Put modules within `src` directory
- [ ] [Chore] Handle scenario where stored settings are no longer relevant
  - e.g. bus stop id has been deprecated

### Work

- [Chore] Fix comments
- [Feature] WebApp based settings
- [Feature] DB backup mechanism
- [Feature] Compare common stops
- [Optimization] Benchmark sort vs min-heap for bus arrival sequence
- [Optimization] Reduce size of Dockerfile (currently around 300 MB)

## Bot commands

List of commands registered with `@BotFather`

```
help - View usage instructions
list - List saved stops
settings - View user configuration settings
```
