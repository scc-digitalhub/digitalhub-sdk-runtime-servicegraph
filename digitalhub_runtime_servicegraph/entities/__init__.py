# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from digitalhub.plugins import (
    Action,
    ExecFamily,
    ExecutableActions,
    FunctionDef,
    RunDef,
    SourceBuilderMixin,
    TaskDef,
)

from digitalhub_runtime_servicegraph.entities._commons.enums import EntityKinds
from digitalhub_runtime_servicegraph.entities.function.servicegraph.entity import FunctionServicegraph
from digitalhub_runtime_servicegraph.entities.function.servicegraph.spec import FunctionSpecServicegraph
from digitalhub_runtime_servicegraph.entities.run._base.entity import RunServicegraphRun
from digitalhub_runtime_servicegraph.entities.run._base.status import RunStatusServicegraphRun
from digitalhub_runtime_servicegraph.entities.run.serve.spec import RunSpecServicegraphRunServe
from digitalhub_runtime_servicegraph.entities.task.serve.spec import TaskSpecServicegraphServe

servicegraph = ExecFamily(
    executable=FunctionDef(
        EntityKinds.FUNCTION_SERVICEGRAPH,
        FunctionSpecServicegraph,
        entity=FunctionServicegraph,
        mixins=(SourceBuilderMixin,),
    ),
    actions={
        ExecutableActions.SERVE: Action(
            task=TaskDef(EntityKinds.TASK_SERVICEGRAPH_SERVE, TaskSpecServicegraphServe),
            run=RunDef(
                EntityKinds.RUN_SERVICEGRAPH_SERVE,
                RunSpecServicegraphRunServe,
                entity=RunServicegraphRun,
                status=RunStatusServicegraphRun,
            ),
        ),
    },
)

entity_plugins = (*servicegraph.plugins(),)
