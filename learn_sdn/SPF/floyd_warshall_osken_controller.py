"""Floyd-Warshall All-Pairs SPF OpenFlow controller."""

import json
import os
import sys
import time

from base_controller import SPFBaseController
from algorithms.floyd_warshall import floyd_warshall

FW_FLOW_COOKIE = 0x464C4F5700000001
FW_FLOW_COOKIE_MASK = 0xFFFFFFFFFFFFFFFF
FW_FLOW_PRIORITY = 100

WEIGHTS_FILE = os.path.join(
    os.path.dirname(__file__),
    "link_weights.json"
)


def _load_weights(path):
    try:
        with open(path) as f:
            data = json.load(f)

        raw = data.get("links", {})

        return {
            tuple(int(x) for x in k.split(":")):
            v.get("bandwidth_mbps", 1)
            for k, v in raw.items()
        }

    except (
        FileNotFoundError,
        json.JSONDecodeError,
        ValueError
    ):
        return {}


class FloydWarshallSwitch(SPFBaseController):

    FLOW_COOKIE = FW_FLOW_COOKIE

    def __init__(self, *args, **kwargs):
        super(FloydWarshallSwitch, self).__init__(*args, **kwargs)

        self._fw_dist = {}
        self._fw_next = {}

        raw_weights = _load_weights(WEIGHTS_FILE)
        self._link_weights = raw_weights

        if raw_weights:
            self.logger.info(
                "[FW-WEIGHTS] loaded %d link weights from %s",
                len(raw_weights),
                WEIGHTS_FILE
            )
        else:
            self.logger.info(
                "[FW-WEIGHTS] no weight file; using hop-count metric"
            )

    def _build_weight_dict(self):

        if not self._link_weights:
            return None

        weights = {}

        for u in self.adjacency:
            for v, _ in self.adjacency[u]:

                key = (min(u, v), max(u, v))

                weight = self._link_weights.get(key, 1)

                weights[(u, v)] = weight
                weights[(v, u)] = weight

        return weights

    def _on_topology_changed(self):

        if not self.switches:
            self._fw_dist = {}
            self._fw_next = {}
            return

        self.logger.info(
            "[FW-COMPUTE] running Floyd-Warshall on %d switches",
            len(self.switches)
        )

        weights = self._build_weight_dict()

        start_time = time.perf_counter()

        self._fw_dist, self._fw_next = floyd_warshall(
            self.adjacency,
            self.switches,
            weights=weights
        )

        end_time = time.perf_counter()

        self.logger.info(
            "[FW-EXECUTION] %.6f ms",
            (end_time - start_time) * 1000
        )

        reachable = sum(
            1
            for u in self.switches
            for v in self.switches
            if (
                u != v and
                self._fw_dist.get(u, {}).get(
                    v,
                    float("inf")
                ) != float("inf")
            )
        )

        total_pairs = len(self.switches) * (
            len(self.switches) - 1
        )

        self.logger.info(
            "[FW-DONE] reachable_pairs=%d/%d",
            reachable,
            total_pairs
        )

    def compute_path(
        self,
        src,
        dst,
        first_port,
        final_port
    ):

        self.logger.info(
            "[PATH-QUERY] Floyd-Warshall s%d -> s%d",
            src,
            dst
        )

        if not self._fw_dist or src not in self._fw_dist:
            self.logger.warning(
                "[FW-NOTREADY] tables not built"
            )
            return []

        if src not in self.switches:
            return []

        if dst not in self.switches:
            return []

        if src == dst:

            self.logger.info(
                "[DISTANCE] s%d -> s%d cost=0",
                src,
                dst
            )

            self.logger.info(
                "[PATH] s%d",
                src
            )

            return [
                (
                    src,
                    first_port,
                    final_port
                )
            ]

        if self._fw_dist[src][dst] == float("inf"):

            self.logger.warning(
                "[PATH-UNREACHABLE] s%d -> s%d",
                src,
                dst
            )

            return []

        node_path = [src]

        current = src

        visited = {src}

        while current != dst:

            nxt = self._fw_next[current][dst]

            if nxt is None:

                self.logger.error(
                    "[PATH-CORRUPT] missing next hop"
                )

                return []

            if nxt in visited:

                self.logger.error(
                    "[PATH-CORRUPT] loop detected"
                )

                return []

            visited.add(nxt)

            node_path.append(nxt)

            current = nxt

        self.logger.info(
            "[DISTANCE] s%d -> s%d cost=%s",
            src,
            dst,
            self._fw_dist[src][dst]
        )

        self.logger.info(
            "[PATH] %s",
            " -> ".join(
                f"s{x}"
                for x in node_path
            )
        )

        result = []

        in_port = first_port

        for s1, s2 in zip(
            node_path[:-1],
            node_path[1:]
        ):

            out_port = self._get_port(
                s1,
                s2
            )

            if out_port is None:

                self.logger.error(
                    "[PATH-PORTMAP] missing port s%d->s%d",
                    s1,
                    s2
                )

                return []

            result.append(
                (
                    s1,
                    in_port,
                    out_port
                )
            )

            in_port = self._get_port(
                s2,
                s1
            )

        result.append(
            (
                dst,
                in_port,
                final_port
            )
        )

        self.logger.info(
            "[PATH-COMPUTED] s%d→s%d: %d hop(s) %d flow entries",
            src,
            dst,
            len(result) - 1,
            len(result) * 2
        )

        return result


if __name__ == '__main__':

    current_file = os.path.abspath(__file__)

    passthrough_args = sys.argv[1:]

    if '--observe-links' not in passthrough_args:
        passthrough_args = (
            ['--observe-links']
            + passthrough_args
        )

    sys.argv = [
        'floyd_warshall_osken_controller',
        *passthrough_args,
        current_file
    ]

    from os_ken.cmd.manager import main

    sys.exit(main())