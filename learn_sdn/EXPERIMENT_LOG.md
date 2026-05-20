# 📝 Template Pencatatan Hasil Eksperimen SPF

Gunakan template ini untuk mencatat hasil setiap eksperimen. Setelah melengkapi semua eksperimen, gunakan data untuk membuat tabel perbandingan di laporan akhir.

---

## EKSPERIMEN 1: Dijkstra + Ring Topology

**Konfigurasi Eksperimen:**
- Tanggal: _______________
- Algoritme: Dijkstra
- Topologi: 3-Layer Campus Ring
- Terminal 1: `python3 SPF/topo-spf_lab.py`
- Terminal 2: `python3 SPF/dijkstra_osken_controller.py`

**Hasil Test h1 → h2 (same switch):**
```
Command: h1 ping -c 5 h2
Timestamp: _______________

--- h2 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms

Hop Count: ___
Path: _______________
```

**Hasil Test h1 → h3 (via s2):**
```
Command: h1 ping -c 5 h3
Timestamp: _______________

--- h3 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms

Hop Count: ___
Path: _______________
Total Latency: ___ ms
```

**Hasil Test h1 → h4 (via s2):**
```
Command: h1 ping -c 5 h4
Timestamp: _______________

--- h4 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms

Hop Count: ___
Path: _______________
Total Latency: ___ ms
```

**Hasil Test h1 → h5 (via s3):**
```
Command: h1 ping -c 5 h5
Timestamp: _______________

--- h5 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms

Hop Count: ___
Path: _______________
Total Latency: ___ ms
```

**Hasil Test h1 → h6 (via s3):**
```
Command: h1 ping -c 5 h6
Timestamp: _______________

--- h6 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms

Hop Count: ___
Path: _______________
Total Latency: ___ ms
```

**Controller Computation Time (dari Terminal 2 logs):**
- Path computation time for h1→h2: ___ ms
- Path computation time for h1→h3: ___ ms
- Path computation time for h1→h4: ___ ms
- Path computation time for h1→h5: ___ ms
- Path computation time for h1→h6: ___ ms

**Ringkasan untuk Dijkstra + Ring:**
| Pair | Hops | Avg Latency (ms) | Bottleneck BW | Computation (ms) |
|------|------|------------------|-------|------------------|
| h1→h2 | ___ | ___ | ___ Mbps | ___ |
| h1→h3 | ___ | ___ | ___ Mbps | ___ |
| h1→h4 | ___ | ___ | ___ Mbps | ___ |
| h1→h5 | ___ | ___ | ___ Mbps | ___ |
| h1→h6 | ___ | ___ | ___ Mbps | ___ |

---

## EKSPERIMEN 2: A* + Ring Topology

**Konfigurasi Eksperimen:**
- Tanggal: _______________
- Algoritme: A*
- Topologi: 3-Layer Campus Ring
- Terminal 1: `python3 SPF/topo-spf_lab.py`
- Terminal 2: `python3 SPF/astar_osken_controller.py`

**Hasil Test h1 → h2:**
```
--- h2 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms
```

**Hasil Test h1 → h3:**
```
--- h3 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms
```

**Hasil Test h1 → h4:**
```
--- h4 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms
```

**Hasil Test h1 → h5:**
```
--- h5 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms
```

**Hasil Test h1 → h6:**
```
--- h6 statistics ---
packets transmitted: ___, received: ___, loss: ___%
min/avg/max/stddev = ___/___/___/___ ms
```

**Ringkasan untuk A* + Ring:**
| Pair | Hops | Avg Latency (ms) | Bottleneck BW | Computation (ms) |
|------|------|------------------|-------|------------------|
| h1→h2 | ___ | ___ | ___ Mbps | ___ |
| h1→h3 | ___ | ___ | ___ Mbps | ___ |
| h1→h4 | ___ | ___ | ___ Mbps | ___ |
| h1→h5 | ___ | ___ | ___ Mbps | ___ |
| h1→h6 | ___ | ___ | ___ Mbps | ___ |

---

## EKSPERIMEN 3: Bellman-Ford + Ring Topology

**Konfigurasi Eksperimen:**
- Tanggal: _______________
- Algoritme: Bellman-Ford
- Topologi: 3-Layer Campus Ring
- Terminal 1: `python3 SPF/topo-spf_lab.py`
- Terminal 2: `python3 SPF/bellman_ford_osken_controller.py`

[Gunakan format yang sama seperti Eksperimen 1 & 2]

**Ringkasan untuk Bellman-Ford + Ring:**
| Pair | Hops | Avg Latency (ms) | Bottleneck BW | Computation (ms) |
|------|------|------------------|-------|------------------|
| h1→h2 | ___ | ___ | ___ Mbps | ___ |
| h1→h3 | ___ | ___ | ___ Mbps | ___ |
| h1→h4 | ___ | ___ | ___ Mbps | ___ |
| h1→h5 | ___ | ___ | ___ Mbps | ___ |
| h1→h6 | ___ | ___ | ___ Mbps | ___ |

---

## EKSPERIMEN 4: Dijkstra + Spine-Leaf Topology

**Konfigurasi Eksperimen:**
- Tanggal: _______________
- Algoritme: Dijkstra
- Topologi: Data Center Spine-Leaf (6-switch, weighted)
- Terminal 1: `python3 SPF/topo-weighted_lab.py`
- Terminal 2: `python3 SPF/dijkstra_osken_controller.py`

[Gunakan format yang sama]

**Ringkasan untuk Dijkstra + Spine-Leaf:**
| Pair | Hops | Avg Latency (ms) | Bottleneck BW | Computation (ms) |
|------|------|------------------|-------|------------------|
| h1→h2 | ___ | ___ | ___ Mbps | ___ |
| h1→h3 | ___ | ___ | ___ Mbps | ___ |
| h1→h4 | ___ | ___ | ___ Mbps | ___ |
| h1→h5 | ___ | ___ | ___ Mbps | ___ |
| h1→h6 | ___ | ___ | ___ Mbps | ___ |

---

## EKSPERIMEN 5: A* + Spine-Leaf Topology

**Konfigurasi Eksperimen:**
- Tanggal: _______________
- Algoritme: A*
- Topologi: Data Center Spine-Leaf (6-switch, weighted)
- Terminal 1: `python3 SPF/topo-weighted_lab.py`
- Terminal 2: `python3 SPF/astar_osken_controller.py`

[Gunakan format yang sama]

**Ringkasan untuk A* + Spine-Leaf:**
| Pair | Hops | Avg Latency (ms) | Bottleneck BW | Computation (ms) |
|------|------|------------------|-------|------------------|
| h1→h2 | ___ | ___ | ___ Mbps | ___ |
| h1→h3 | ___ | ___ | ___ Mbps | ___ |
| h1→h4 | ___ | ___ | ___ Mbps | ___ |
| h1→h5 | ___ | ___ | ___ Mbps | ___ |
| h1→h6 | ___ | ___ | ___ Mbps | ___ |

---

## EKSPERIMEN 6: Bellman-Ford + Spine-Leaf Topology

**Konfigurasi Eksperimen:**
- Tanggal: _______________
- Algoritme: Bellman-Ford
- Topologi: Data Center Spine-Leaf (6-switch, weighted)
- Terminal 1: `python3 SPF/topo-weighted_lab.py`
- Terminal 2: `python3 SPF/bellman_ford_osken_controller.py`

[Gunakan format yang sama]

**Ringkasan untuk Bellman-Ford + Spine-Leaf:**
| Pair | Hops | Avg Latency (ms) | Bottleneck BW | Computation (ms) |
|------|------|------------------|-------|------------------|
| h1→h2 | ___ | ___ | ___ Mbps | ___ |
| h1→h3 | ___ | ___ | ___ Mbps | ___ |
| h1→h4 | ___ | ___ | ___ Mbps | ___ |
| h1→h5 | ___ | ___ | ___ Mbps | ___ |
| h1→h6 | ___ | ___ | ___ Mbps | ___ |

---

# 📊 RINGKASAN HASIL AKHIR - Tabel Perbandingan

## Tabel 1: Ring Topology (Uniform Weights = 100 Mbps)

```
Perbandingan Algoritme pada Ring Topology
Path: h1 → h3 (via s1-s2)

| Algoritme      | Hops | Avg Latency (ms) | BW (Mbps) | Comp Time (ms) |
|----------------|------|------------------|-----------|----------------|
| Dijkstra       | ___  | ___              | ___       | ___            |
| A*            | ___  | ___              | ___       | ___            |
| Bellman-Ford  | ___  | ___              | ___       | ___            |
```

## Tabel 2: Spine-Leaf Topology (Heterogeneous Weights)

```
Perbandingan Algoritme pada Spine-Leaf Topology
Path: h1 → h5 (key bottleneck analysis)

| Algoritme      | Hops | Avg Latency (ms) | BW (Mbps) | Comp Time (ms) |
|----------------|------|------------------|-----------|----------------|
| Dijkstra       | ___  | ___              | ___       | ___            |
| A*            | ___  | ___              | ___       | ___            |
| Bellman-Ford  | ___  | ___              | ___       | ___            |
```

---

## 📋 Catatan dan Observations

### Ring Topology
**Ekspektasi:**
- Semua algoritme akan memilih path yang sama (karena weights uniform)
- Latency akan uniform (2ms per hop)
- Dijkstra & A* harus lebih cepat dari Bellman-Ford
- Hop count akan minimal (1-2 hops untuk reach neighbor layer)

**Actual Results:**
[Tulis observasi Anda]

### Spine-Leaf Topology
**Ekspektasi:**
- Dijkstra akan memilih hop-minimal path (bisa bottleneck)
- Path s1→s2→s4→s6 memiliki BW 1000 Mbps (high-spine)
- Path s1→s4 bottleneck 50 Mbps (shortcut)
- Bellman-Ford mungkin lebih lambat tapi robust

**Actual Results:**
[Tulis observasi Anda]

---

## ✅ Checklist Eksperimen

- [ ] Eksperimen 1: Dijkstra + Ring (selesai & data tercatat)
- [ ] Eksperimen 2: A* + Ring (selesai & data tercatat)
- [ ] Eksperimen 3: Bellman-Ford + Ring (selesai & data tercatat)
- [ ] Eksperimen 4: Dijkstra + Spine-Leaf (selesai & data tercatat)
- [ ] Eksperimen 5: A* + Spine-Leaf (selesai & data tercatat)
- [ ] Eksperimen 6: Bellman-Ford + Spine-Leaf (selesai & data tercatat)

---

**Last Updated:** _______________  
**Researcher:** _______________  
**Status:** _______________
