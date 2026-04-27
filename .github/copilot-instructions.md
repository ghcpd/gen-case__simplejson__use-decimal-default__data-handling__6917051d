# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest simplejson/tests/test_dump.py::TestDictEncodingPaths::test_mixed_value_types simplejson/tests/test_float.py::TestFloat::test_float_range simplejson/tests/test_float.py::TestFloat::test_floats -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
