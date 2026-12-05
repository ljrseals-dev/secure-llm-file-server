# Execution Notes

- All Python recipes include a `self_test()` path that can be run without external services.
- Recipe 07 requires the `cryptography` package for the encryption round-trip; it skips cleanly if absent.
- Recipe 08 and the end-to-end manifest are illustrative Kubernetes YAML; they require a real confidential-computing capable cluster to provide the guarantees claimed by Plane 2.
- Recipe 12 measures relative overhead on the host CPU; GPU numbers will differ.
- Torch-dependent experiments from the original monograph are intentionally omitted from the self-test suite so the package remains usable in minimal environments.
