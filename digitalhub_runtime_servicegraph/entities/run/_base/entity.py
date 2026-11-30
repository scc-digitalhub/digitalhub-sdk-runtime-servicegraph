# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

from digitalhub.plugins import Run, ServeRunMixin

from digitalhub_runtime_servicegraph.entities.run._base.spec import RunSpecServicegraphRun
from digitalhub_runtime_servicegraph.entities.run._base.status import RunStatusServicegraphRun


class RunServicegraphRun(ServeRunMixin, Run[RunSpecServicegraphRun, RunStatusServicegraphRun]):
    """
    RunServicegraphRun class.
    """

    def _setup_execution(self) -> None:
        """
        Setup run execution.
        """
        self.refresh()
