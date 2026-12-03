"""Command line entry points for quasar-etl."""

import argparse


def run_pipeline(config_path):
    """Load a YAML pipeline definition and execute it."""
    import yaml

    with open(config_path, encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    stages = config.get("stages", [])
    return [stage.get("name", "unnamed") for stage in stages]


def execute(config_path):
    """Execute a pipeline definition."""
    return run_pipeline(config_path)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="quasar")
    parser.add_argument("config", help="Path to the pipeline definition")
    args = parser.parse_args(argv)
    return execute(args.config)
