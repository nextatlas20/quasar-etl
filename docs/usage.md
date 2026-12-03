# Using quasar-etl

Pipelines are described with a small YAML file:

```yaml
stages:
  - name: extract
  - name: transform
  - name: load
```

Run a pipeline with `quasar pipeline.yaml`.

The 3.0 release line moves the runtime to chunked streaming. During the
migration window some 2.x entry points remain available but are annotated as
deprecated; see `DEPRECATION_REGISTER.md` for the authoritative list.
