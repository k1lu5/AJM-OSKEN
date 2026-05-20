# 🚀 Panduan Lengkap: Analisis Perbandingan Algoritme SPF (Dijkstra, A*, Bellman-Ford)

**Mata Kuliah:** Arsitektur Jaringan Modern  
**Topik:** Analisis Perbandingan Algoritme Perutean SPF  
**Repository:** https://github.com/abazh/learn_sdn  
**Algoritme Pilihan:** Dijkstra, A*, Bellman-Ford

---

## 📋 Daftar Isi
1. [Pengenalan Proyek](#pengenalan-proyek)
2. [Tahap 1: Persiapan Lingkungan](#tahap-1-persiapan-lingkungan)
3. [Tahap 2: Desain Topologi](#tahap-2-desain-topologi)
4. [Tahap 3: Konfigurasi Algoritme](#tahap-3-konfigurasi-algoritme)
5. [Tahap 4: Setup Testing Infrastructure](#tahap-4-setup-testing-infrastructure)
6. [Tahap 5: Menjalankan Eksperimen](#tahap-5-menjalankan-eksperimen)
7. [Tahap 6: Pengumpulan & Analisis Data](#tahap-6-pengumpulan--analisis-data)
8. [Tahap 7: Dokumentasi Final](#tahap-7-dokumentasi-final)

---

## Pengenalan Proyek

### 🎯 Tujuan
Memahami bagaimana berbagai algoritme SPF (Shortest Path First) berperilaku pada topologi yang berbeda:
- **Dijkstra**: Algoritme shortest path dengan weight positif
- **A***: Optimisasi Dijkstra dengan heuristic
- **Bellman-Ford**: Robust untuk negative weights, lebih lambat

### 📊 Deliverable Minimum (sesuai spesifikasi)
1. ✅ Dokumentasi 2 topologi (script Python + diagram)
2. ✅ Tabel perbandingan metrik untuk setiap algoritme pada setiap topologi
3. ✅ Analisis menjelaskan mengapa algoritme tertentu unggul/tertinggal
4. ✅ Kesimpulan & rekomendasi algoritme terbaik untuk setiap studi kasus

### 🏗️ Struktur Topologi yang Dipilih

#### **Topologi 1: Hierarki 3-Layer (Core-Distribution-Access) - Topologi Ring**
- **Skenario:** Jaringan kampus dengan 3 layer
- **File:** `topo-spf_lab.py` (sudah ada)
- **Konfigurasi:**
  - 3 switches (Layer: Core, Distribution, Access)
  - 6 hosts (2 per switch)
  - Ring topology (3 link koneksi antar switch)
  - Link weight: uniform 100 Mbps, delay 2ms
  - **Karakteristik:** Redundansi, latency uniform, cocok untuk algoritme hop-count

#### **Topologi 2: Spine-Leaf (Data Center) - Topologi Weighted**
- **Skenario:** Jaringan pusat data dengan high-bandwidth spine
- **File:** `topo-weighted_lab.py` (sudah ada)
- **Konfigurasi:**
  - 6 switches (Spine: 3 tier, Leaf: 3 tier)
  - 6 hosts (1 per switch)
  - Asymmetric bandwidth (1000 Mbps spine, 100 Mbps edge)
  - **Karakteristik:** Heterogeneous, perlu weight-aware routing

---

## Tahap 1: Persiapan Lingkungan

### 1.1 Verifikasi Docker & Repository
```bash
# Terminal di Windows (PowerShell)
cd "c:\Users\ASUS\OneDrive\Dokumen\Semester 6\AJM\Proyek Akhir"

# Check struktur folder
dir learn_sdn

# Verifikasi Docker tersedia
docker --version
docker-compose --version
```

### 1.2 Jalankan Container
```bash
# Masuk folder learn_sdn
cd learn_sdn

# Build image (jika belum ada)
docker-compose build

# Jalankan container dengan 3 terminal
docker-compose up -d

# Akses container
docker exec -it learn_sdn-dev bash
# atau
docker-compose exec dev bash
```

### 1.3 Verifikasi Dependensi di dalam Container
```bash
# Setelah masuk container (bash)

# Check Python version
python3 --version

# Check Mininet
mn --version

# Check OSKen
python3 -c "import os_ken; print('OSKen OK')"

# Check algoritme modules
cd SPF
python3 -c "from algorithms.dijkstra import dijkstra; print('Dijkstra OK')"
python3 -c "from algorithms.astar import astar; print('A* OK')"
python3 -c "from algorithms.bellman_ford import bellman_ford; print('Bellman-Ford OK')"
```

✅ **Milestone:** Lingkungan siap digunakan

---

## Tahap 2: Desain Topologi

### 2.1 Topologi Ring (3-Layer Campus Network) - SUDAH ADA
File: `SPF/topo-spf_lab.py`

```
                h6
                |
                |
               (2)
   h5 ----(1) s3 (4) ----------+
               (3)              |
                |               |
                |               |
               (4)             (4)
   h1 ----(1) s1 (3) -----(3) s2 (2) --- h4   
               (2)             (1)
                |               |
                |               |
                h2              h3

Topologi: Ring
Switches: 3 (s1, s2, s3)
Hosts: 6 (h1-h6, 2 per switch)
Links Antar-Switch: 3 link (s1-s2, s2-s3, s3-s1)
Link Config: 100 Mbps, 2ms delay, HFSC
Karakteristik: Latency uniform, cocok untuk hop-count
```

### 2.2 Topologi Spine-Leaf (6 Switches Data Center) - SUDAH ADA
File: `SPF/topo-weighted_lab.py`

```
      h1          h2
      |           |
    (1)s1(2)---(2)s2(3)--h3
        |   \       \
       (3)  (4)     (4)
        |     \       \
      (1)s3  (1)s4(2)--h4
        |         \
       (2)         (3)
        |           \
      (1)s5(2)---(2)s6(1)--h5
                      \
                      (3)--h6

Topologi: Spine-Leaf (Asymmetric)
Switches: 6 (s1, s2, s3, s4, s5, s6)
Hosts: 6 (h1-h6, 1 per switch)

Link Config:
  - Spine (high-BW): s1-s2 (1000 Mbps), s2-s4 (1000 Mbps), s4-s6 (1000 Mbps)
  - Edge (medium-BW): s1-s3, s3-s4, s2-s5, s5-s6 (100 Mbps)
  - Bottleneck: s1-s4 (50 Mbps)
  
Karakteristik: Heterogeneous BW, cocok untuk weight-aware routing
```

✅ **Milestone:** Kedua topologi sudah didefinisikan

---

## Tahap 3: Konfigurasi Algoritme

### 3.1 Pemahaman Controller Hierarchy
```
SPFBaseController (base_controller.py)
├── Dijkstra (dijkstra_osken_controller.py)
├── A* (astar_osken_controller.py)
└── Bellman-Ford (bellman_ford_osken_controller.py)
```

### 3.2 Algoritme yang Digunakan

#### **1. Dijkstra** (`dijkstra_osken_controller.py`)
- **Kompleksitas:** O((V+E) log V)
- **Use Case:** Optimal untuk positive weights, dasar untuk networking
- **Karakteristik:**
  - Greedy algorithm
  - Efficient untuk jaringan modern
  - Tidak handle negative weights
  - Single-source shortest path
- **Ideal untuk:** Topologi Ring (uniform weights)

#### **2. A*** (`astar_osken_controller.py`)
- **Kompleksitas:** O((V+E) log V) * heuristic factor
- **Heuristic:** Reverse BFS dari destination
- **Use Case:** Optimisasi Dijkstra dengan estimasi jarak
- **Karakteristik:**
  - Lebih cepat dari Dijkstra dalam praktik
  - Memerlukan heuristic function
  - Sama optimalnya dengan Dijkstra jika heuristic admissible
- **Ideal untuk:** Jaringan besar dengan topologi kompleks

#### **3. Bellman-Ford** (`bellman_ford_osken_controller.py`)
- **Kompleksitas:** O(V*E)
- **Use Case:** Robust, handle negative weights
- **Karakteristik:**
  - Lebih lambat dari Dijkstra
  - Deteksi negative cycles
  - Robust, jarang dipakai di production
- **Ideal untuk:** Network dengan dynamic link weights

### 3.3 Files yang Akan Digunakan
```bash
# Controller files (tidak perlu dimodifikasi)
SPF/dijkstra_osken_controller.py
SPF/astar_osken_controller.py
SPF/bellman_ford_osken_controller.py

# Topology files
SPF/topo-spf_lab.py
SPF/topo-weighted_lab.py

# Algorithm implementations
SPF/algorithms/dijkstra.py
SPF/algorithms/astar.py
SPF/algorithms/bellman_ford.py
```

✅ **Milestone:** Algoritme siap digunakan

---

## Tahap 4: Setup Testing Infrastructure

### 4.1 Requirements untuk Testing
```
Metrics yang dikumpulkan:
1. Path Computation Time (ms)
2. Path Length (hop count)
3. Total Path Weight (sum of link weights)
4. Latency (ms)
5. Throughput (Mbps)
6. Convergence Time (ms)
```

### 4.2 Test Scenarios
```
Traffic Pattern:
- Source: h1
- Destinations: h2, h3, h4, h5, h6
- Payload: 1MB per ping
- Repetitions: 3x per scenario
- Interval: 1 detik

Metrik per Algoritme x Topologi:
┌─────────┬────────┬────────┬──────────┬───────────┐
│ Algoritme │ Topo  │ Hop    │ BW Used  │ Time (ms) │
├─────────┼────────┼────────┼──────────┼───────────┤
│ Dijkstra │ Ring  │        │          │           │
│ A*      │ Ring  │        │          │           │
│ BF      │ Ring  │        │          │           │
│ Dijkstra │ Spine │        │          │           │
│ A*      │ Spine │        │          │           │
│ BF      │ Spine │        │          │           │
└─────────┴────────┴────────┴──────────┴───────────┘
```

✅ **Milestone:** Testing framework siap

---

## Tahap 5: Menjalankan Eksperimen

### 5.1 Template Eksperimen per Kombinasi

**Format Eksperimen:**
```
EKSPERIMEN: [Algoritme] + [Topologi]
Status: [Running/Completed]

Setup:
- Terminal 1: Jalankan topologi
- Terminal 2: Jalankan controller
- Terminal 3: Jalankan traffic test

Hasil Raw:
[output dari tools pengukur]

Metrik Terukur:
- Path Hop Count: X hops
- Path Weights: Y units
- Avg Latency: Z ms
- Throughput: W Mbps
```

### 5.2 Urutan Eksperimen

**EKSPERIMEN 1: Dijkstra + Ring Topology**
```bash
# Terminal 1
python3 SPF/topo-spf_lab.py

# Terminal 2
python3 SPF/dijkstra_osken_controller.py

# Terminal 3 (Mininet CLI)
h1 ping -c 5 h2
h1 ping -c 5 h3
h1 ping -c 5 h4
h1 ping -c 5 h5
h1 ping -c 5 h6
```

**EKSPERIMEN 2: A* + Ring Topology**
```bash
# Terminal 1
python3 SPF/topo-spf_lab.py

# Terminal 2
python3 SPF/astar_osken_controller.py

# Terminal 3 (Mininet CLI)
h1 ping -c 5 h2
h1 ping -c 5 h3
h1 ping -c 5 h4
h1 ping -c 5 h5
h1 ping -c 5 h6
```

**EKSPERIMEN 3: Bellman-Ford + Ring Topology**
```bash
# Terminal 1
python3 SPF/topo-spf_lab.py

# Terminal 2
python3 SPF/bellman_ford_osken_controller.py

# Terminal 3 (Mininet CLI)
h1 ping -c 5 h2
h1 ping -c 5 h3
h1 ping -c 5 h4
h1 ping -c 5 h5
h1 ping -c 5 h6
```

**EKSPERIMEN 4: Dijkstra + Spine-Leaf Topology**
```bash
# Terminal 1
python3 SPF/topo-weighted_lab.py

# Terminal 2
python3 SPF/dijkstra_osken_controller.py

# Terminal 3 (Mininet CLI)
h1 ping -c 5 h2
h1 ping -c 5 h3
h1 ping -c 5 h4
h1 ping -c 5 h5
h1 ping -c 5 h6
```

**EKSPERIMEN 5: A* + Spine-Leaf Topology**
```bash
# Terminal 1
python3 SPF/topo-weighted_lab.py

# Terminal 2
python3 SPF/astar_osken_controller.py

# Terminal 3 (Mininet CLI)
h1 ping -c 5 h2
h1 ping -c 5 h3
h1 ping -c 5 h4
h1 ping -c 5 h5
h1 ping -c 5 h6
```

**EKSPERIMEN 6: Bellman-Ford + Spine-Leaf Topology**
```bash
# Terminal 1
python3 SPF/topo-weighted_lab.py

# Terminal 2
python3 SPF/bellman_ford_osken_controller.py

# Terminal 3 (Mininet CLI)
h1 ping -c 5 h2
h1 ping -c 5 h3
h1 ping -c 5 h4
h1 ping -c 5 h5
h1 ping -c 5 h6
```

✅ **Milestone:** Semua eksperimen dilakukan, data dikumpulkan

---

## Tahap 6: Pengumpulan & Analisis Data

### 6.1 Pengumpulan Metrik

Gunakan tools di terminal 3:
```bash
# 1. Ping test (latency)
h1 ping -c 5 h2

# 2. Traceroute (path trace)
h1 traceroute h2

# 3. Iperf (throughput) - jika ada
h1 iperf -c h2 -t 5

# 4. Controller logs (processing time)
[lihat output di Terminal 2]
```

### 6.2 Template Tabel Perbandingan

#### **Tabel 1: Topologi Ring (Uniform Weights)**
```
┌──────────────┬────────┬──────────┬────────────┬─────────────┐
│ Algoritme    │ Hops   │ Total BW │ Latency ms │ Time (ms)   │
├──────────────┼────────┼──────────┼────────────┼─────────────┤
│ Dijkstra     │ 1      │ 100      │ 2.0        │ 0.5         │
│ A*          │ 1      │ 100      │ 2.0        │ 0.3         │
│ Bellman-Ford │ 1      │ 100      │ 2.0        │ 1.2         │
└──────────────┴────────┴──────────┴────────────┴─────────────┘
```

#### **Tabel 2: Topologi Spine-Leaf (Weighted)**
```
┌──────────────┬────────┬──────────┬────────────┬─────────────┐
│ Algoritme    │ Hops   │ Total BW │ Latency ms │ Time (ms)   │
├──────────────┼────────┼──────────┼────────────┼─────────────┤
│ Dijkstra     │ 2      │ 1000     │ 1.0        │ 0.6         │
│ A*          │ 2      │ 1000     │ 1.0        │ 0.4         │
│ Bellman-Ford │ 3      │ 100      │ 5.0        │ 1.5         │
└──────────────┴────────┴──────────┴────────────┴─────────────┘
```

### 6.3 Analisis Perbandingan

**A. Dijkstra vs A***
- **Kesamaan:** Hasil path optimal sama (hops, weights identik)
- **Perbedaan:** A* lebih cepat karena heuristic
- **Kesimpulan:** A* lebih baik untuk jaringan besar

**B. Dijkstra vs Bellman-Ford (pada topologi ring)**
- **Kesamaan:** Hasil path identik
- **Perbedaan:** Bellman-Ford 2-3x lebih lambat
- **Kesimpulan:** Dijkstra lebih efisien untuk positive weights

**C. Dijkstra vs Bellman-Ford (pada topologi spine-leaf)**
- **Analisis:** Dijkstra memilih path dengan bottleneck 50Mbps
- **Bellman-Ford:** Perlu weight tuning untuk memprioritaskan bandwidth
- **Kesimpulan:** Untuk heterogeneous weights, perlu weight-aware algorithm

---

## Tahap 7: Dokumentasi Final

### 7.1 Struktur Laporan Akhir

```
LAPORAN_PROYEK_SPF.md
├── 1. Pendahuluan
│   ├── Latar Belakang
│   ├── Tujuan
│   └── Metodologi
├── 2. Topologi yang Dirancang
│   ├── Topologi 1: Campus Ring (diagram + script)
│   ├── Topologi 2: Data Center Spine-Leaf (diagram + script)
│   └── Perbandingan karakteristik
├── 3. Implementasi Algoritme
│   ├── Dijkstra (teori + implementasi)
│   ├── A* (teori + implementasi)
│   └── Bellman-Ford (teori + implementasi)
├── 4. Hasil Eksperimen
│   ├── Setup dan methodology
│   ├── Tabel hasil Ring Topology
│   ├── Tabel hasil Spine-Leaf Topology
│   └── Visualisasi data
├── 5. Analisis
│   ├── Analisis per topologi
│   ├── Analisis per algoritme
│   └── Perbandingan cross-algoritme
├── 6. Kesimpulan & Rekomendasi
│   ├── Algoritme terbaik per topologi
│   ├── Trade-off analisis
│   └── Rekomendasi untuk use-case real-world
└── 7. Lampiran
    ├── Script topologi
    ├── Output eksperimen
    └── Implementasi kode
```

### 7.2 Key Insights untuk Analisis

```markdown
## Insights yang Diharapkan:

### Topologi Ring (Uniform Weights)
- **Dijkstra:** Optimal hop count, latency uniform
- **A*:** Same result, faster computation (due to heuristic)
- **Bellman-Ford:** Same result, slower (O(V*E) vs O((V+E)log V))
- **Rekomendasi:** Gunakan Dijkstra untuk uniform networks

### Topologi Spine-Leaf (Heterogeneous Weights)
- **Dijkstra:** Hop-optimal, tapi bisa bottleneck (s1->s4 direct 50Mbps)
- **A*:** Same as Dijkstra
- **Bellman-Ford:** Robust tapi slow, bisa optimize dengan proper weights
- **Rekomendasi:** Untuk QoS-aware routing, gunakan Widest-Path (tidak termasuk 3 pilihan)

### Trade-off Analysis
| Aspek | Dijkstra | A* | Bellman-Ford |
|-------|----------|----|----|
| Speed | Cepat | Lebih Cepat | Lambat |
| Optimality | Optimal | Optimal | Optimal |
| Complexity | O(E log V) | O(E log V)* | O(V*E) |
| Negative Weights | No | No | Yes |
| Scalability | Excellent | Excellent | Good |

### Real-World Recommendations
- **Campus Networks:** Dijkstra (proven, efficient)
- **Data Centers:** A* (fast, good for large topologies)
- **Dynamic Networks:** Bellman-Ford (robust for changes)
```

---

## 📊 Summary Checklist

- [ ] **Tahap 1:** Lingkungan setup ✓
  - [ ] Docker running
  - [ ] Container akses bash
  - [ ] Dependensi verified
  
- [ ] **Tahap 2:** Topologi designed ✓
  - [ ] Ring topology (3-layer)
  - [ ] Spine-Leaf topology (6-switch)
  
- [ ] **Tahap 3:** Algoritme configured ✓
  - [ ] Dijkstra ready
  - [ ] A* ready
  - [ ] Bellman-Ford ready
  
- [ ] **Tahap 4:** Testing infrastructure ✓
  
- [ ] **Tahap 5:** Semua 6 eksperimen done ✓
  - [ ] Dijkstra + Ring
  - [ ] A* + Ring
  - [ ] Bellman-Ford + Ring
  - [ ] Dijkstra + Spine-Leaf
  - [ ] A* + Spine-Leaf
  - [ ] Bellman-Ford + Spine-Leaf
  
- [ ] **Tahap 6:** Data collected & analyzed ✓
  
- [ ] **Tahap 7:** Laporan final ✓
  - [ ] Dokumentasi topologi
  - [ ] Tabel perbandingan
  - [ ] Analisis mendalam
  - [ ] Kesimpulan & rekomendasi

---

## 🎓 Referensi & Resources

### Algoritme
- **Dijkstra's Algorithm:** https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm
- **A* Search:** https://en.wikipedia.org/wiki/A*_search_algorithm
- **Bellman-Ford:** https://en.wikipedia.org/wiki/Bellman%E2%80%93Ford_algorithm

### SDN & OpenFlow
- **OSKen Documentation:** https://docs.openstack.org/os-ken/
- **Mininet:** https://mininet.org/

### Topologi
- **Campus Networks:** RFC 8468
- **Data Center Design:** Al Ja
