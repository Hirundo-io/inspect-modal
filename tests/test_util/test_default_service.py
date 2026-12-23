"""Tests for the shared Compose default service selection."""

import pytest
from inspect_ai.util import ComposeConfig, ComposeService
from inspect_sandboxes._util.compose import find_default_service


@pytest.mark.parametrize(
    ("services", "expected"),
    [
        # x-default wins over the "default" name
        (
            {
                "default": ComposeService(image="python:3.11"),
                "api": ComposeService.model_validate(
                    {"image": "python:3.12", "x-default": True}
                ),
            },
            "api",
        ),
        # "default" wins when no service sets x-default
        (
            {
                "web": ComposeService(image="nginx:latest"),
                "default": ComposeService(image="python:3.12"),
            },
            "default",
        ),
        # "main" is the fallback name
        (
            {
                "web": ComposeService(image="nginx:latest"),
                "main": ComposeService(image="python:3.12"),
            },
            "main",
        ),
        # otherwise the first service
        (
            {
                "web": ComposeService(image="nginx:latest"),
                "api": ComposeService(image="python:3.12"),
            },
            "web",
        ),
    ],
)
def test_find_default_service(
    services: dict[str, ComposeService], expected: str
) -> None:
    name, service = find_default_service(ComposeConfig(services=services))

    assert name == expected
    assert service == services[expected]
