#!/bin/bash
# Test Helper Script untuk eksperimen SPF
# Script ini membantu menjalankan dan mengumpulkan hasil test

set -e

TOPOLOGY=$1
ALGORITHM=$2

if [ -z "$TOPOLOGY" ] || [ -z "$ALGORITHM" ]; then
    echo "Usage: ./run_experiment.sh <topology> <algorithm>"
    echo ""
    echo "Topologies:"
    echo "  ring           - 3-switch ring topology"
    echo "  spine-leaf     - 6-switch spine-leaf topology"
    echo ""
    echo "Algorithms:"
    echo "  dijkstra       - Dijkstra's algorithm"
    echo "  astar          - A* algorithm"
    echo "  bellman-ford   - Bellman-Ford algorithm"
    echo ""
    echo "Example: ./run_experiment.sh ring dijkstra"
    exit 1
fi

# Determine topology file
case "$TOPOLOGY" in
    ring)
        TOPO_FILE="SPF/topo-spf_lab.py"
        TOPO_NAME="3-Layer Campus Ring"
        ;;
    spine-leaf|spf|mesh)
        TOPO_FILE="SPF/topo-weighted_lab.py"
        TOPO_NAME="Data Center Spine-Leaf"
        ;;
    *)
        echo "Error: Unknown topology '$TOPOLOGY'"
        exit 1
        ;;
esac

# Determine controller file
case "$ALGORITHM" in
    dijkstra)
        CTRL_FILE="SPF/dijkstra_osken_controller.py"
        ALGO_NAME="Dijkstra"
        ;;
    astar)
        CTRL_FILE="SPF/astar_osken_controller.py"
        ALGO_NAME="A*"
        ;;
    bellman-ford|bf)
        CTRL_FILE="SPF/bellman_ford_osken_controller.py"
        ALGO_NAME="Bellman-Ford"
        ;;
    *)
        echo "Error: Unknown algorithm '$ALGORITHM'"
        exit 1
        ;;
esac

# Print configuration
echo "=============================================================="
echo "SPF Experiment Configuration"
echo "=============================================================="
echo "Topology:     $TOPO_NAME ($TOPOLOGY)"
echo "Algorithm:    $ALGO_NAME"
echo "Topo File:    $TOPO_FILE"
echo "Ctrl File:    $CTRL_FILE"
echo "=============================================================="
echo ""

# Validate files exist
if [ ! -f "$TOPO_FILE" ]; then
    echo "Error: Topology file not found: $TOPO_FILE"
    exit 1
fi

if [ ! -f "$CTRL_FILE" ]; then
    echo "Error: Controller file not found: $CTRL_FILE"
    exit 1
fi

# Create experiment log file
LOG_DIR="experiments"
mkdir -p "$LOG_DIR"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
LOG_FILE="$LOG_DIR/${TOPOLOGY}_${ALGORITHM}_${TIMESTAMP}.log"

echo "Log file: $LOG_FILE"
echo ""
echo "=============================================================="
echo "INSTRUCTIONS (3 Terminal Setup Required)"
echo "=============================================================="
echo ""
echo "Terminal 1: Start topology"
echo "  $ python3 $TOPO_FILE"
echo ""
echo "Terminal 2: Start controller"
echo "  $ python3 $CTRL_FILE"
echo ""
echo "Terminal 3: Run traffic tests in Mininet CLI"
echo "  mininet> h1 ping -c 5 h2"
echo "  mininet> h1 ping -c 5 h3"
echo "  mininet> h1 ping -c 5 h4"
echo "  mininet> h1 ping -c 5 h5"
echo "  mininet> h1 ping -c 5 h6"
echo ""
echo "  Or for throughput test:"
echo "  mininet> h1 iperf -c h2 -t 5"
echo ""
echo "=============================================================="
echo ""
echo "Press Enter to continue or Ctrl+C to cancel..."
read

# Record experiment start
{
    echo "=============================="
    echo "SPF Experiment Log"
    echo "=============================="
    echo "Timestamp: $TIMESTAMP"
    echo "Topology: $TOPO_NAME"
    echo "Algorithm: $ALGO_NAME"
    echo "Topo File: $TOPO_FILE"
    echo "Ctrl File: $CTRL_FILE"
    echo ""
    echo "Instructions:"
    echo "1. Terminal 1: python3 $TOPO_FILE"
    echo "2. Terminal 2: python3 $CTRL_FILE"
    echo "3. Terminal 3: mininet> h1 ping -c 5 h[2-6]"
    echo ""
    echo "Started at: $(date)"
    echo "=============================="
    echo ""
} > "$LOG_FILE"

echo "Experiment ready. Check terminals and record results in:"
echo "  $LOG_FILE"
