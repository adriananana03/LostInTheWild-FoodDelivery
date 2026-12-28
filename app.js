let locations = [];
let trails = [];
let graph = {};

function log(msg) {
    const out = document.getElementById('output');
    out.textContent += '\n' + msg;
    out.scrollTop = out.scrollHeight;
}

function clearLog() {
    document.getElementById('output').textContent = '';
}

function parseCSV(text) {
    const lines = text.trim().split('\n');
    const headers = lines[0].split(',');
    return lines.slice(1).map(line => {
        const vals = line.split(',');
        const obj = {};
        headers.forEach((h, i) => obj[h.trim()] = (vals[i] || '').trim());
        return obj;
    });
}

function loadData() {
    Promise.all([
        fetch('locations.csv').then(r => r.text()),
        fetch('trails.csv').then(r => r.text())
    ]).then(([locText, trailText]) => {
        locations = parseCSV(locText).map(l => ({
            ...l,
            elevation: parseInt(l.elevation),
            risk_level: parseInt(l.risk_level),
            supplies: l.supplies === 'none' ? [] : l.supplies.split('|')
        }));
        trails = parseCSV(trailText).map(t => ({
            ...t,
            distance: parseFloat(t.distance),
            travel_time: parseFloat(t.travel_time),
            danger_score: parseFloat(t.danger_score)
        }));
        buildGraph();
        log(`[info] Loaded ${locations.length} locations and ${trails.length} trails`);
    });
}

function buildGraph() {
    graph = {};
    locations.forEach(l => graph[l.location_id] = {});
    trails.filter(t => t.status === 'open').forEach(t => {
        const edge = { distance: t.distance, travel_time: t.travel_time, danger_score: t.danger_score };
        graph[t.source][t.destination] = { ...edge };
        graph[t.destination][t.source] = { ...edge };
    });
}

function insertionSort(arr, key, desc) {
    const res = arr.map(x => ({...x}));
    for (let i = 1; i < res.length; i++) {
        const cur = res[i]; let j = i - 1;
        while (j >= 0 && (desc ? res[j][key] < cur[key] : res[j][key] > cur[key])) {
            res[j+1] = res[j]; j--;
        }
        res[j+1] = cur;
    }
    return res;
}

function mergeSort(arr, key, desc) {
    if (arr.length <= 1) return arr;
    const mid = Math.floor(arr.length / 2);
    const L = mergeSort(arr.slice(0, mid), key, desc);
    const R = mergeSort(arr.slice(mid), key, desc);
    const res = []; let i = 0, j = 0;
    while (i < L.length && j < R.length) {
        if (desc ? L[i][key] >= R[j][key] : L[i][key] <= R[j][key]) res.push(L[i++]);
        else res.push(R[j++]);
    }
    return res.concat(L.slice(i)).concat(R.slice(j));
}

function showLocations() {
    clearLog();
    log(`--- Locations (${locations.length}) ---`);
    locations.forEach(l => log(`${l.location_id} | ${l.name} | risk ${l.risk_level} | elev ${l.elevation}`));
}

function showTrails() {
    clearLog();
    log(`--- Trails (${trails.length}) ---`);
    trails.forEach(t => log(`${t.source} <-> ${t.destination} | dist ${t.distance} | time ${t.travel_time} | danger ${t.danger_score} | ${t.status}`));
}

function runSort() {
    const key = document.getElementById('sortKey').value;
    const algo = document.getElementById('sortAlgo').value;
    const res = algo === 'insertion' ? insertionSort(locations, key, false) : mergeSort(locations, key, false);
    clearLog();
    log(`Sorted by ${key} using ${algo}:`);
    res.forEach(l => log(`${l.location_id} | ${l.name} | risk ${l.risk_level} | elev ${l.elevation}`));
}

function runLinearSearch() {
    const key = document.getElementById('searchKey').value;
    let target = document.getElementById('searchTarget').value.trim();
    if (key === 'risk_level') target = parseInt(target);
    const matches = locations.filter(l => l[key] == target);
    clearLog();
    log(`Linear search for ${key}=${target}: ${matches.length} matches`);
    matches.forEach(l => log(`${l.location_id} | ${l.name} | risk ${l.risk_level}`));
}

function runBinarySearch() {
    const key = document.getElementById('searchKey').value;
    let target = document.getElementById('searchTarget').value.trim();
    if (key === 'risk_level') target = parseInt(target);
    const sorted = mergeSort(locations, key, false);
    let lo = 0, hi = sorted.length - 1, found = -1;
    while (lo <= hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (sorted[mid][key] == target) { found = mid; break; }
        if (sorted[mid][key] < target) lo = mid + 1; else hi = mid - 1;
    }
    clearLog();
    log(`[notice] Binary search requires ascending-sorted data (auto-sorted).`);
    if (found === -1) { log(`No matches for ${key}=${target}`); return; }
    let L = found, R = found;
    while (L > 0 && sorted[L-1][key] == target) L--;
    while (R < sorted.length-1 && sorted[R+1][key] == target) R++;
    const matches = sorted.slice(L, R+1);
    log(`Binary search for ${key}=${target}: ${matches.length} matches`);
    matches.forEach(l => log(`${l.location_id} | ${l.name} | risk ${l.risk_level}`));
}

function runDFS() {
    const start = document.getElementById('startNode').value.trim();
    const visited = new Set(), order = [], stack = [start];
    while (stack.length) {
        const v = stack.pop();
        if (visited.has(v)) continue;
        visited.add(v); order.push(v);
        for (const n of Object.keys(graph[v] || {}).sort().reverse()) {
            if (!visited.has(n)) stack.push(n);
        }
    }
    clearLog();
    log(`DFS from ${start}: ${order.length} locations`);
    log(order.join(' -> '));
}

function runBFS() {
    const start = document.getElementById('startNode').value.trim();
    const dest = document.getElementById('destNode').value.trim();
    const queue = [start], pred = { [start]: null };
    let found = false;
    while (queue.length) {
        const v = queue.shift();
        for (const n of Object.keys(graph[v] || {}).sort()) {
            if (pred[n] !== undefined) continue;
            pred[n] = v;
            if (n === dest) { found = true; queue.length = 0; break; }
            queue.push(n);
        }
    }
    clearLog();
    if (!found) { log(`BFS ${start}->${dest}: unreachable`); return; }
    const path = []; let cur = dest;
    while (cur !== null) { path.unshift(cur); cur = pred[cur]; }
    log(`BFS (fewest segments): ${path.join(' -> ')}`);
}

function runDijkstra() {
    const start = document.getElementById('startNode').value.trim();
    const dest = document.getElementById('destNode').value.trim();
    const weight = document.getElementById('weight').value;
    const dist = { [start]: 0 }, pred = { [start]: null }, visited = new Set();
    const heap = [[0, start]];
    while (heap.length) {
        heap.sort((a, b) => a[0] - b[0]);
        const [d, v] = heap.shift();
        if (visited.has(v)) continue;
        visited.add(v);
        if (v === dest) break;
        for (const [n, edge] of Object.entries(graph[v] || {})) {
            if (visited.has(n)) continue;
            const nd = d + edge[weight];
            if (nd < (dist[n] ?? Infinity)) {
                dist[n] = nd; pred[n] = v; heap.push([nd, n]);
            }
        }
    }
    clearLog();
    if (!(dest in dist)) { log(`Dijkstra (${weight}) ${start}->${dest}: unreachable`); return; }
    const path = []; let cur = dest;
    while (cur !== null) { path.unshift(cur); cur = pred[cur]; }
    log(`Dijkstra (${weight}): ${path.join(' -> ')} (cost ${dist[dest].toFixed(2)})`);
}

function runTrailChange() {
    const src = document.getElementById('chgSrc').value.trim();
    const dst = document.getElementById('chgDst').value.trim();
    const status = document.getElementById('chgStatus').value;
    const trail = trails.find(t => (t.source === src && t.destination === dst) || (t.source === dst && t.destination === src));
    if (!trail) { log(`Trail ${src}<->${dst} not found`); return; }
    trail.status = status;
    buildGraph();
    clearLog();
    log(`Trail ${src}<->${dst} is now ${status}. Graph rebuilt.`);
}

loadData();