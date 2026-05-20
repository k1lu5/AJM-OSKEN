# ⚡ Quick Start Guide: Menjalankan Eksperimen SPF Step-by-Step

**Status:** Ready to Execute  
**Estimasi Waktu:** 2-3 jam untuk 6 eksperimen  
**Requirement:** 3 terminal (atau tab dalam container)

---

## 📍 Tahap 0: Pre-Flight Check

### Setup Container (1x executein Windows PowerShell)
```powershell
# Windows PowerShell (di c:\Users\ASUS\OneDrive\Dokumen\Semester 6\AJM\Proyek Akhir)
cd learn_sdn

# Start container
docker-compose up -d

# Verify container running
docker ps | findstr learn_sdn

# Access container bash
docker exec -it learn_sdn-dev bash
```

### Verify Inside Container
```bash
# Test Python & dependencies
python3 --version
python3 -c "import os_ken; print('✓ OSKen OK')"
python3 -c "from mininet.net import Mininet; print('✓ Mininet OK')"

# Check files exist
ls -la SPF/topo-spf_lab.py
ls -la SPF/topo-weighted_lab.py
ls -la SPF/dijkstra_osken_controller.py
ls -la SPF/astar_osken_controller.py
ls -la SPF/bellman_ford_osken_controller.py

echo "✓ All files present!"
```

---

## 🔄 Tahap 1: Ring Topology Experiments

### Eksperimen 1.1: Dijkstra + Ring

**Buka 3 terminal di dalam container:**

**Terminal 1 (Topology):**
```bash
cd /home/learn_sdn/learn_sdn
echo "=== EKSPERIMEN 1.1: Dijkstra + Ring ===" >> /tmp/exp1.log
echo "Start time: $(date)" >> /tmp/exp1.log
python3 SPF/topo-spf_lab.py
```

**Terminal 2 (Controller):**
```bash
cd /home/learn_sdn/learn_sdn
echo "Starting Dijkstra controller..."
python3 SPF/dijkstra_osken_controller.py 2>&1 | tee /tmp/dijkstra_ring.log
```

**Terminal 3 (Test Traffic) - Setelah Mininet CLI siap:**
```
# Wait for: mininet> prompt in Terminal 1

mininet> h1 ping -c 5 h2
# Record: min/avg/max

mininet> h1 ping -c 5 h3
# Record: min/avg/max

mininet> h1 ping -c 5 h4
# Record: min/avg/max

mininet> h1 ping -c 5 h5
# Record: min/avg/max

mininet> h1 ping -c 5 h6
# Record: min/avg/max

mininet> traceroute h3
# Record: path hops

mininet> exit
```

**Catat hasil di EXPERIMENT_LOG.md → Eksperi 1**

---

### Eksperimen 1.2: A* + Ring

**Terminal 1 (Topology - restart):**
```bash
python3 SPF/topo-spf_lab.py
```

**Terminal 2 (Controller - GANTI ke A*):**
```bash
python3 SPF/astar_osken_controller.py 2>&1 | tee /tmp/astar_ring.log
```

**Terminal 3 (Test Traffic - sama seperti 1.1):**
```
mininet> h1 ping -c 5 h2
mininet> h1 ping -c 5 h3
mininet> h1 ping -c 5 h4
mininet> h1 ping -c 5 h5
mininet> h1 ping -c 5 h6
mininet> exit
```

**Catat hasil di EXPERIMENT_LOG.md → Eksperi 2**

---

### Eksperimen 1.3: Bellman-Ford + Ring

**Terminal 1 (Topology - restart):**
```bash
python3 SPF/topo-spf_lab.py
```

**Terminal 2 (Controller - GANTI ke Bellman-Ford):**
```bash
python3 SPF/bellman_ford_osken_controller.py 2>&1 | tee /tmp/bellman_ford_ring.log
```

**Terminal 3 (Test Traffic - sama):**
```
mininet> h1 ping -c 5 h2
mininet> h1 ping -c 5 h3
mininet> h1 ping -c 5 h4
mininet> h1 ping -c 5 h5
mininet> h1 ping -c 5 h6
mininet> exit
```

**Catat hasil di EXPERIMENT_LOG.md → Eksperi 3**

---

## 🔄 Tahap 2: Spine-Leaf Topology Experiments

### Eksperimen 2.1: Dijkstra + Spine-Leaf

**Terminal 1 (Topology - GANTI ke Spine-Leaf):**
```bash
echo "=== EKSPERIMEN 2.1: Dijkstra + Spine-Leaf ===" >> /tmp/exp2.log
python3 SPF/topo-weighted_lab.py
```

**Terminal 2 (Controller - Dijkstra):**
```bash
python3 SPF/dijkstra_osken_controller.py 2>&1 | tee /tmp/dijkstra_spine.log
```

**Terminal 3 (Test Traffic):**
```
mininet> h1 ping -c 5 h2
mininet> h1 ping -c 5 h3
mininet> h1 ping -c 5 h4
mininet> h1 ping -c 5 h5
mininet> h1 ping -c 5 h6

# IMPORTANT: Track h1->h4 carefully (bottleneck shortcut)
# Expected: Dijkstra pilih s1->s4 (1 hop, 50 Mbps bottleneck)
# vs alternative: s1->s2->s4 (2 hops, 1000 Mbps)

mininet> traceroute h4
# Should show: h1 → s1 → s4 → h4

mininet> exit
```

**Catat hasil di EXPERIMENT_LOG.md → Eksperi 4**

---

### Eksperimen 2.2: A* + Spine-Leaf

**Terminal 1 (Topology - restart Spine-Leaf):**
```bash
python3 SPF/topo-weighted_lab.py
```

**Terminal 2 (Controller - A*):**
```bash
python3 SPF/astar_osken_controller.py 2>&1 | tee /tmp/astar_spine.log
```

**Terminal 3 (Test Traffic - sama):**
```
mininet> h1 ping -c 5 h2
mininet> h1 ping -c 5 h3
mininet> h1 ping -c 5 h4
mininet> h1 ping -c 5 h5
mininet> h1 ping -c 5 h6
mininet> traceroute h4
mininet> exit
```

**Catat hasil di EXPERIMENT_LOG.md → Eksperi 5**

---

### Eksperimen 2.3: Bellman-Ford + Spine-Leaf

**Terminal 1 (Topology - restart Spine-Leaf):**
```bash
python3 SPF/topo-weighted_lab.py
```

**Terminal 2 (Controller - Bellman-Ford):**
```bash
python3 SPF/bellman_ford_osken_controller.py 2>&1 | tee /tmp/bellman_ford_spine.log
```

**Terminal 3 (Test Traffic - sama):**
```
mininet> h1 ping -c 5 h2
mininet> h1 ping -c 5 h3
mininet> h1 ping -c 5 h4
mininet> h1 ping -c 5 h5
mininet> h1 ping -c 5 h6
mininet> traceroute h4
mininet> exit
```

**Catat hasil di EXPERIMENT_LOG.md → Eksperi 6**

---

## 📊 Tahap 3: Data Processing & Analysis

### Step 1: Collect All Raw Data
```bash
# Inside container
cd /tmp

# Gabungkan semua logs
cat dijkstra_ring.log astar_ring.log bellman_ford_ring.log > ring_all.log
cat dijkstra_spine.log astar_spine.log bellman_ford_spine.log > spine_all.log

# Copy ke working directory
cp ring_all.log /home/learn_sdn/learn_sdn/experiments/
cp spine_all.log /home/learn_sdn/learn_sdn/experiments/
```

### Step 2: Compile Results into EXPERIMENT_LOG.md
```
Dari Terminal 3 outputs, isi:
- Min/Avg/Max latency untuk setiap h1→hX pair
- Hop count (dari traceroute)
- Controller computation time (dari Terminal 2 logs)
```

### Step 3: Generate Comparison Tables
```bash
# Inside container
cd SPF

# Run metrics collector untuk generate sample comparison
python3 metrics_collector.py

# Output: experiments/report_*.md
```

### Step 4: Manual Analysis
```
Buka EXPERIMENT_LOG.md:
1. Isi Tabel 1 (Ring) dengan data actual
2. Isi Tabel 2 (Spine-Leaf) dengan data actual
3. Tulis observations di section "Catatan dan Observations"
```

---

## 📝 Tahap 4: Generate Final Report

### Copy Template & Fill
```bash
# Copy template
cp LAPORAN_TEMPLATE.md LAPORAN_PROYEK_SPF_FINAL.md

# Edit di text editor:
# - Isi blanks (_____) dengan data actual
# - Copy tabel dari EXPERIMENT_LOG.md
# - Tulis analysis section
```

### Checklist Laporan
```
□ Section 1: Pendahuluan (describe your experiments)
□ Section 2: Topologi (2 topologi dengan diagram)
  □ Ring topology details
  □ Spine-Leaf topology details
□ Section 3: Algoritme (3 algoritme dijelaskan)
  □ Dijkstra explanation & complexity
  □ A* explanation & complexity
  □ Bellman-Ford explanation & complexity
□ Section 4: Hasil Eksperimen (6 eksperimen)
  □ Tabel hasil per eksperimen
  □ Path analysis
  □ Controller timing
□ Section 5: Analisis
  □ Per-topology analysis (Ring + Spine-Leaf)
  □ Algorithm comparison table
  □ Trade-off analysis
□ Section 6: Kesimpulan & Rekomendasi
  □ Key findings
  □ Per-topology recommendations
  □ Implementation checklist
□ Section 7: Referensi (sudah provided)
□ Lampiran: (scripts + raw data)
```

---

## 🎯 Key Metrics to Track

### Ring Topology (h1→h3 path)
```
EXPECTED RESULTS (Dijkstra):
- Hop count: 1 (s1→s2)
- Latency: ~2-3 ms
- Bandwidth: 100 Mbps
- Computation time: < 1 ms

A* should be:
- Same hop count (1)
- Same latency (~2-3 ms)
- Computation time: < computation time dijkstra

Bellman-Ford should be:
- Same hop count (1)
- Same latency (~2-3 ms)
- Computation time: 2-3x dijkstra
```

### Spine-Leaf Topology - Critical Path (h1→h4)
```
EXPECTED RESULTS (Dijkstra - hop-minimal):
- Selected path: s1→s4 (direct shortcut)
- Hops: 1
- Latency: ~10 ms (high due to 10ms link delay)
- Bottleneck BW: 50 Mbps ⚠️

ALTERNATIVE path available:
- s1→s2→s4: 2 hops, ~2 ms, 1000 Mbps

KEY INSIGHT:
Dijkstra/A* prefer 1 hop despite BW bottleneck!
This shows hop-count priority > bandwidth.

ANALYSIS POINT:
For QoS networks needing BW-aware routing,
would need Widest-Path or similar algorithm.
```

---

## 🐛 Troubleshooting

### Problem: "Connection refused" (controller)
```bash
# Check if OSKen running
ps aux | grep os_ken

# Restart controller
pkill -f "os_ken"
sleep 2
python3 SPF/dijkstra_osken_controller.py
```

### Problem: "Mininet> not appearing"
```bash
# Topology not fully initialized, wait 10-15 seconds
# If still not appearing, check Terminal 1 for errors
```

### Problem: "ping: name or service not known"
```bash
# Hosts not discovered yet
# Wait 5-10 seconds after Mininet CLI appears
# Then retry ping
```

### Problem: "Traceroute not working"
```bash
# Traceroute might not be available in Mininet image
# Gunakan ping + controller logs untuk path info
# atau install: apt-get install iputils-traceroute
```

---

## ⏱️ Timeline Eksperimen

```
Ring Topology:
  Eksperimen 1 (Dijkstra):     ~15 min
  Eksperimen 2 (A*):           ~15 min
  Eksperimen 3 (Bellman-Ford): ~15 min
  Subtotal Ring:               ~45 min

Spine-Leaf Topology:
  Eksperimen 4 (Dijkstra):     ~15 min
  Eksperimen 5 (A*):           ~15 min
  Eksperimen 6 (Bellman-Ford): ~15 min
  Subtotal Spine-Leaf:         ~45 min

Data Processing & Analysis:
  Collect + Compile:           ~30 min
  Analysis + Write:            ~60-90 min

TOTAL TIME: ~3-4 hours
```

---

## ✅ Final Verification Checklist

**Sebelum serah:**
- [ ] Semua 6 eksperimen selesai dijalankan
- [ ] Semua data tercatat di EXPERIMENT_LOG.md
- [ ] Minimal 2 topologi didokumentasikan + diagram
- [ ] Minimal 3 algoritme dianalisis + kompleksitas
- [ ] Tabel perbandingan lengkap (Ring + Spine-Leaf)
- [ ] Analysis section menjelaskan mengapa algoritme unggul/tertinggal
- [ ] Kesimpulan & rekomendasi per topologi ada
- [ ] Laporan dalam format Markdown (.md) dengan struktur jelas
- [ ] Semua file source code (topologi, controller, algoritme) tersedia
- [ ] Referensi & bibliography included

---

## 🚀 Now You're Ready!

Start dengan:
```bash
# Terminal 1
docker exec -it learn_sdn-dev bash
cd learn_sdn

# Then follow "Tahap 1" steps above
python3 SPF/topo-spf_lab.py
```

**Happy experimenting! 🎉**

Untuk bantuan: lihat PANDUAN_PROYEK_SPF.md untuk penjelasan lengkap.
