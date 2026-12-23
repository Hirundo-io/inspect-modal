# Inspect Sandboxes

> [!NOTE]
> This is a temporary Modal-only fork of [meridianlabs-ai/inspect_sandboxes](https://github.com/meridianlabs-ai/inspect_sandboxes), based on [v0.6.1](https://github.com/meridianlabs-ai/inspect_sandboxes/tree/v0.6.1). It drops the Daytona and E2B providers and their SDKs, and keeps the `inspect-sandboxes` package name so that it replaces the upstream package instead of installing beside it. Install it from this repository: `inspect-sandboxes` on PyPI is the upstream package, with all three providers.
>
> ```bash
> pip install "inspect-sandboxes @ git+https://github.com/Hirundo-io/inspect-modal@<full commit SHA>"
> ```

The `inspect-sandboxes` Python package provides cloud sandbox environments for [Inspect AI](https://inspect.aisi.org.uk/) evaluations. Each sample runs in a managed sandbox on Modal while the Inspect process runs locally on your machine.

This lets you run evaluations without a local Docker daemon or your own Kubernetes cluster, and scale to many concurrent samples beyond what fits on a single machine.

## Documentation

See the [documentation](https://meridianlabs-ai.github.io/inspect_sandboxes/) for installation, a provider quick start, and full configuration options for each provider.

## Development

```bash
# Install dependencies
make install

# Run tests (skips integration tests)
make test

# Run all tests including integration tests
make test-all

# Run type checking and linting
make check
```
