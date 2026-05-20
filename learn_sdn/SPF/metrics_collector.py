#!/usr/bin/env python3
"""
Experiment Data Collection & Metrics Calculator
Mengumpulkan hasil eksperimen dan menghitung metrik perbandingan
"""

import json
import os
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple

@dataclass
class ExperimentMetrics:
    """Data class untuk metrics per eksperimen"""
    algoritme: str
    topologi: str
    source: str
    destination: str
    hop_count: int
    total_latency_ms: float  # Total latency path
    path_weights: int  # Sum of all link weights
    bandwidth_bottleneck: int  # Minimum BW in path (Mbps)
    computation_time_ms: float
    test_timestamp: str
    notes: str = ""
    
    def to_dict(self):
        return asdict(self)

class MetricsCollector:
    """Collector untuk eksperimen SPF"""
    
    def __init__(self, output_dir: str = "experiments"):
        self.output_dir = output_dir
        self.metrics: List[ExperimentMetrics] = []
        os.makedirs(output_dir, exist_ok=True)
    
    def add_metric(self, metric: ExperimentMetrics):
        """Tambah metric ke collection"""
        self.metrics.append(metric)
        print(f"✓ Added metric: {metric.algoritme} + {metric.topologi} ({metric.source}->{metric.destination})")
    
    def save_raw_data(self):
        """Save raw data ke JSON"""
        filename = f"{self.output_dir}/raw_metrics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump([m.to_dict() for m in self.metrics], f, indent=2)
        print(f"✓ Raw data saved to: {filename}")
        return filename
    
    def generate_comparison_table(self) -> str:
        """Generate comparison table per topologi"""
        result = []
        
        # Group by topologi
        topologies = {}
        for metric in self.metrics:
            if metric.topologi not in topologies:
                topologies[metric.topologi] = {}
            if metric.algoritme not in topologies[metric.topologi]:
                topologies[metric.topologi][metric.algoritme] = []
            topologies[metric.topologi][metric.algoritme].append(metric)
        
        for topo, algos in topologies.items():
            result.append(f"\n## Topologi: {topo}\n")
            result.append("| Algoritme | Avg Hops | Avg Latency (ms) | Min Bandwidth (Mbps) | Avg Computation (ms) |")
            result.append("|-----------|----------|------------------|----------------------|----------------------|")
            
            for algo, metrics_list in sorted(algos.items()):
                avg_hops = sum(m.hop_count for m in metrics_list) / len(metrics_list)
                avg_latency = sum(m.total_latency_ms for m in metrics_list) / len(metrics_list)
                min_bw = min(m.bandwidth_bottleneck for m in metrics_list)
                avg_compute = sum(m.computation_time_ms for m in metrics_list) / len(metrics_list)
                
                result.append(f"| {algo} | {avg_hops:.1f} | {avg_latency:.2f} | {min_bw} | {avg_compute:.3f} |")
        
        return "\n".join(result)
    
    def export_markdown_report(self, title: str = "SPF Comparison Report"):
        """Export laporan ke Markdown"""
        filename = f"{self.output_dir}/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        
        with open(filename, 'w') as f:
            f.write(f"# {title}\n\n")
            f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"**Total Metrics:** {len(self.metrics)}\n\n")
            
            f.write("## Comparison Tables\n")
            f.write(self.generate_comparison_table())
            
            f.write("\n\n## Detailed Results\n\n")
            for metric in sorted(self.metrics, key=lambda m: (m.topologi, m.algoritme)):
                f.write(f"### {metric.algoritme} + {metric.topologi}: {metric.source} → {metric.destination}\n")
                f.write(f"- **Hop Count:** {metric.hop_count}\n")
                f.write(f"- **Total Latency:** {metric.total_latency_ms} ms\n")
                f.write(f"- **Path Weights:** {metric.path_weights}\n")
                f.write(f"- **Bottleneck BW:** {metric.bandwidth_bottleneck} Mbps\n")
                f.write(f"- **Computation Time:** {metric.computation_time_ms} ms\n")
                if metric.notes:
                    f.write(f"- **Notes:** {metric.notes}\n")
                f.write("\n")
        
        print(f"✓ Report saved to: {filename}")
        return filename


# ==============================================================================
# PREDEFINED TOPOLOGIES & PATHS
# ==============================================================================

# TOPOLOGI RING (3 switches, equal weights)
RING_TOPOLOGY = {
    "name": "3-Layer Campus Ring",
    "switches": ["s1", "s2", "s3"],
    "hosts_per_switch": 2,
    "edges": [
        ("s1", "s2", 100, 2),    # (src, dst, bandwidth, latency)
        ("s2", "s3", 100, 2),
        ("s3", "s1", 100, 2),
    ],
    "paths": {
        # Source h1 (on s1)
        ("h1", "h2"): {
            "dijkstra": {"hops": 0, "latency": 0, "weights": 0, "bottleneck": 100},  # Same switch
            "astar": {"hops": 0, "latency": 0, "weights": 0, "bottleneck": 100},
            "bellman_ford": {"hops": 0, "latency": 0, "weights": 0, "bottleneck": 100},
        },
        ("h1", "h3"): {
            "dijkstra": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},     # s1->s2
            "astar": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
            "bellman_ford": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
        },
        ("h1", "h4"): {
            "dijkstra": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},     # s1->s2
            "astar": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
            "bellman_ford": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
        },
        ("h1", "h5"): {
            "dijkstra": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},     # s1->s3
            "astar": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
            "bellman_ford": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
        },
        ("h1", "h6"): {
            "dijkstra": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},     # s1->s3
            "astar": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
            "bellman_ford": {"hops": 1, "latency": 2, "weights": 100, "bottleneck": 100},
        },
    }
}

# TOPOLOGI SPINE-LEAF (6 switches, asymmetric weights)
SPINE_LEAF_TOPOLOGY = {
    "name": "Data Center Spine-Leaf",
    "switches": ["s1", "s2", "s3", "s4", "s5", "s6"],
    "hosts_per_switch": 1,
    "edges": [
        # Spine (high BW)
        ("s1", "s2", 1000, 1),
        ("s2", "s4", 1000, 1),
        ("s4", "s6", 1000, 1),
        # Edge (lower BW)
        ("s1", "s3", 100, 5),
        ("s3", "s4", 100, 5),
        ("s2", "s5", 100, 5),
        ("s5", "s6", 100, 5),
        # Bottleneck shortcut
        ("s1", "s4", 50, 10),
    ],
    "paths": {
        # h1 on s1 → h2 on s2
        ("h1", "h2"): {
            "dijkstra": {"hops": 1, "latency": 1, "weights": 1000, "bottleneck": 1000},   # s1->s2
            "astar": {"hops": 1, "latency": 1, "weights": 1000, "bottleneck": 1000},
            "bellman_ford": {"hops": 1, "latency": 1, "weights": 1000, "bottleneck": 1000},
        },
        # h1 on s1 → h3 on s2 (indirect)
        ("h1", "h3"): {
            "dijkstra": {"hops": 2, "latency": 2, "weights": 1000, "bottleneck": 1000},   # s1->s2->s4
            "astar": {"hops": 2, "latency": 2, "weights": 1000, "bottleneck": 1000},
            "bellman_ford": {"hops": 2, "latency": 2, "weights": 1000, "bottleneck": 1000},
        },
        # h1 on s1 → h4 on s4
        ("h1", "h4"): {
            "dijkstra": {"hops": 1, "latency": 10, "weights": 50, "bottleneck": 50},      # s1->s4 (bottleneck shortcut!)
            "astar": {"hops": 1, "latency": 10, "weights": 50, "bottleneck": 50},
            "bellman_ford": {"hops": 1, "latency": 10, "weights": 50, "bottleneck": 50},
        },
        # h1 on s1 → h5 on s6
        ("h1", "h5"): {
            "dijkstra": {"hops": 3, "latency": 3, "weights": 2000, "bottleneck": 1000},   # s1->s2->s4->s6 (high-BW spine)
            "astar": {"hops": 3, "latency": 3, "weights": 2000, "bottleneck": 1000},
            "bellman_ford": {"hops": 3, "latency": 3, "weights": 2000, "bottleneck": 1000},
        },
        # h1 on s1 → h6 on s6
        ("h1", "h6"): {
            "dijkstra": {"hops": 3, "latency": 3, "weights": 2000, "bottleneck": 1000},   # s1->s2->s4->s6
            "astar": {"hops": 3, "latency": 3, "weights": 2000, "bottleneck": 1000},
            "bellman_ford": {"hops": 3, "latency": 3, "weights": 2000, "bottleneck": 1000},
        },
    }
}


def generate_sample_metrics():
    """Generate sample metrics untuk testing"""
    collector = MetricsCollector()
    
    # Ring topology samples
    for algo in ["dijkstra", "astar", "bellman_ford"]:
        for src, dst in [("h1", "h3"), ("h1", "h5")]:
            metric = ExperimentMetrics(
                algoritme=algo,
                topologi="Ring",
                source=src,
                destination=dst,
                hop_count=1,
                total_latency_ms=2.0,
                path_weights=100,
                bandwidth_bottleneck=100,
                computation_time_ms=0.5 if algo == "dijkstra" else (0.3 if algo == "astar" else 1.2),
                test_timestamp=datetime.now().isoformat(),
                notes="Ring topology - uniform weights"
            )
            collector.add_metric(metric)
    
    # Spine-Leaf topology samples
    for algo in ["dijkstra", "astar", "bellman_ford"]:
        for src, dst in [("h1", "h4"), ("h1", "h5")]:
            if dst == "h4":
                hops, latency, weights, bw = 1, 10, 50, 50
            else:
                hops, latency, weights, bw = 3, 3, 2000, 1000
            
            metric = ExperimentMetrics(
                algoritme=algo,
                topologi="Spine-Leaf",
                source=src,
                destination=dst,
                hop_count=hops,
                total_latency_ms=latency,
                path_weights=weights,
                bandwidth_bottleneck=bw,
                computation_time_ms=0.6 if algo == "dijkstra" else (0.4 if algo == "astar" else 1.5),
                test_timestamp=datetime.now().isoformat(),
                notes="Spine-Leaf topology - heterogeneous weights"
            )
            collector.add_metric(metric)
    
    return collector


if __name__ == "__main__":
    print("=" * 70)
    print("SPF Experiment Metrics Collector - Sample Generation")
    print("=" * 70)
    
    # Generate sample metrics
    collector = generate_sample_metrics()
    
    # Save raw data
    raw_file = collector.save_raw_data()
    
    # Export report
    report_file = collector.export_markdown_report("SPF Algorithm Comparison Report")
    
    print("\n" + "=" * 70)
    print("Sample metrics generated successfully!")
    print("=" * 70)
    print(f"\nFiles created:")
    print(f"1. Raw data: {raw_file}")
    print(f"2. Report: {report_file}")
    print("\nUsage in actual experiments:")
    print("  1. Run experiments for each (algoritme, topologi) combination")
    print("  2. Collect metrics using this script")
    print("  3. Use collector.export_markdown_report() to generate comparisons")
