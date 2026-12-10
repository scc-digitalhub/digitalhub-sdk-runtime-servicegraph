# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from unittest import mock

import pytest
from digitalhub.factory.registry import registry

from digitalhub_runtime_servicegraph.entities._commons.enums import EntityKinds
from digitalhub_runtime_servicegraph.entities.function.servicegraph.crud import new_function_servicegraph
from digitalhub_runtime_servicegraph.entities.function.servicegraph.entity import FunctionServicegraph
from digitalhub_runtime_servicegraph.entities.function.servicegraph.models import ServicegraphSourceCode
from digitalhub_runtime_servicegraph.entities.function.servicegraph.spec import FunctionSpecServicegraph


class TestFunctionSpecServicegraph:
    """Unit tests for the typed FunctionSpecServicegraph model."""

    def test_defaults_to_none(self):
        spec = FunctionSpecServicegraph()
        assert spec.source is None

    def test_source_set(self):
        src = {"source": "src/handler.yaml"}
        spec = FunctionSpecServicegraph(source=src)
        assert isinstance(spec.source, ServicegraphSourceCode)
        assert spec.source.source == src["source"]

    def test_to_dict(self):
        spec = FunctionSpecServicegraph(source={"source": "src/main.yaml"})
        assert spec.to_dict() == {"source": {"lang": "yaml", "source": "src/main.yaml"}}

    def test_a_stored_function_with_image_is_still_read(self):
        spec = FunctionSpecServicegraph.from_dict({"source": {"source": "src/main.yaml"}, "image": "myimage:1.0"})
        assert spec.to_dict()["image"] == "myimage:1.0"

    def test_post_build_source_check_uses_nested_source_model(self):
        executable = object.__new__(FunctionServicegraph)
        executable.spec = FunctionSpecServicegraph(source={"source": "s3://bucket/source.yaml"})

        assert executable._post_build_source_check() is executable

    def test_builder_routes_top_level_source_code(self):
        builder = registry.get_entity_builder(EntityKinds.FUNCTION_SERVICEGRAPH.value)

        function = builder.build(
            kind=builder.ENTITY_KIND,
            project="project",
            name="function",
            code="services: {}",
        )

        assert function.spec.source.base64 == "c2VydmljZXM6IHt9"
        assert function.spec.source.lang == "yaml"

    def test_image_is_not_a_servicegraph_function_field(self):
        builder = registry.get_entity_builder(EntityKinds.FUNCTION_SERVICEGRAPH.value)

        with pytest.raises(TypeError, match="image"):
            builder.build(kind=builder.ENTITY_KIND, project="project", name="function", code="services: {}", image="x")

    def test_new_function_servicegraph_takes_no_image(self):
        crud = "digitalhub_runtime_servicegraph.entities.function.servicegraph.crud"
        with mock.patch(f"{crud}.new_function") as new_function, pytest.raises(TypeError, match="image"):
            new_function_servicegraph(project="project", name="function", code="services: {}", image="x")
        new_function.assert_not_called()
