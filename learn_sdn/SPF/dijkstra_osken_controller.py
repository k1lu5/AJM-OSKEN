"""Dijkstra SPF OpenFlow controller.

Single-source shortest path forwarding using Dijkstra's algorithm.

Complexity:   O((V+E) log V) per path query
Metric:       weighted shortest path
Multipath:    no
ECMP:         no
"""

import os
import sys
import time

from base_controller import SPFBaseController
from algorithms.dijkstra import dijkstra

SPF_FLOW_COOKIE = 0x5346500000000001
SPF_FLOW_COOKIE_MASK = 0xFFFFFFFFFFFFFFFF
SPF_FLOW_PRIORITY = 100


class DijkstraSwitch(SPFBaseController):
    """
    Single shortest-path forwarding using Dijkstra's algorithm.
    """

    FLOW_COOKIE = SPF_FLOW_COOKIE

    def compute_path(self, src, dst, first_port, final_port):
        """
        Compute shortest path using weighted Dijkstra.
        """

        self.logger.info(
            "[PATH-QUERY] Dijkstra s%d -> s%d",
            src,
            dst
        )

        #
        # WEIGHTED RING TOPOLOGY
        #
        # Skenario:
        #
        # s1 ---2--- s2
        #  \         /
        #   \       /
        #    10    2
        #      \  /
        #       s3
        #
        # Jalur s1->s3:
        # langsung = 10
        # lewat s2 = 4
        #
        weights = {
            (1,2): 5,
            (2,1): 5,

            (2,3): 5,
            (3,2): 5,

            (1,3): 1,
            (3,1): 1,
        }

        start_time = time.perf_counter()

        distance, previous = dijkstra(
            self.adjacency,
            src,
            weights=weights
        )

        end_time = time.perf_counter()

        execution_ms = (end_time - start_time) * 1000

        reachable = sum(
            1
            for d in distance.values()
            if d != float("inf")
        )

        self.logger.info(
            "[SPF-DONE] s%d->s%d reachable=%d/%d",
            src,
            dst,
            reachable,
            len(distance)
        )

        self.logger.info(
            "[EXECUTION] %.6f ms",
            execution_ms
        )

        self.logger.info(
            "[DISTANCE] s%d -> s%d cost=%s",
            src,
            dst,
            distance.get(dst)
        )

        return self._reconstruct_path(
            src,
            dst,
            first_port,
            final_port,
            distance,
            previous
        )


if __name__ == '__main__':

    current_file = os.path.abspath(__file__)

    passthrough_args = sys.argv[1:]

    if '--observe-links' not in passthrough_args:
        passthrough_args = ['--observe-links'] + passthrough_args

    sys.argv = [
        'dijkstra_osken_controller',
        *passthrough_args,
        current_file
    ]

    from os_ken.cmd.manager import main
    import sys as _sys

    _sys.exit(main())