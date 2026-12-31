// Exhaustive support bound for the matching case of Erdos 827.
// c++ -O3 -std=c++17 Erdos827MatchingSweep.cpp -o /tmp/sweep827
// /tmp/sweep827
// Does not assume the old twelve points are all bad.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>

namespace {
constexpr int target = 153;
constexpr int all = (1 << 12) - 1;
struct Swap {
    int i, j, edge; // positions, then the mask of their two line labels
};
struct Layer {
    Swap adj[12][4], chosen[6];
    int deg[12]{};
};
struct Sweep {
    int sizes[7]{}, layers = 0;
    int slot[24], missing[12];
    int windows[1 << 12]{}, used[1 << 12]{};
    long long prefixes[67]{};

    // A line still meeting m other lines must appear in m future layers.
    // Each matching has one representative in the recursion on its least
    // undecided label. Distinct slot choices are retained separately.
    bool match(Layer& layer, int d, int budget, unsigned free, int skip, int n) {
        if (skip == __builtin_popcount(free)) {
            for (unsigned x = free; x; x &= x - 1)
                if (missing[__builtin_ctz(x)] > layers - d - 1) return false;
            for (int t = 0; t < n; ++t) {
                const auto [i, j, e] = layer.chosen[t];
                ++used[e];
                --missing[slot[i]];
                --missing[slot[j]];
                std::swap(slot[i], slot[j]);
                for (int u = 0; u < t; ++u) ++windows[e | layer.chosen[u].edge];
            }
            bool found = visit(d + 1, budget);
            for (int t = 0; t < n; ++t) {
                const auto [i, j, e] = layer.chosen[t];
                --used[e];
                ++missing[slot[i]];
                ++missing[slot[j]];
                std::swap(slot[i], slot[j]);
                for (int u = 0; u < t; ++u) --windows[e | layer.chosen[u].edge];
            }
            return found;
        }
        int p = __builtin_ctz(free);
        for (int z = 0; z < layer.deg[p]; ++z) {
            const auto [i, j, e] = layer.adj[p][z];
            if ((e & free) != unsigned(e)) continue;
            int left = budget;
            for (int t = 0; t < n; ++t) left -= windows[e | layer.chosen[t].edge] > 0;
            if (left < 0) continue;
            layer.chosen[n] = {i, j, e};
            if (match(layer, d, left, free ^ e, skip, n + 1)) return true;
        }
        return skip && missing[p] <= layers - d - 1 &&
               match(layer, d, budget, free ^ (1u << p), skip - 1, n);
    }

    bool visit(int d, int budget) {
        ++prefixes[d];
        if (d == layers) return true;
        Layer layer;
        // Delete both copies of any line with no intersections left.
        // At a final intersection tangent to the shrinking circle, any
        // choice of a neighboring copy suffices since that line disappears.
        for (int i = 0; i < 24; ++i) {
            if (!missing[slot[i]]) continue;
            int j = (i + 1) % 24;
            while (!missing[slot[j]]) j = (j + 1) % 24;
            int a = slot[i], b = slot[j], e = (1 << a) | (1 << b);
            if (a == b || used[e]) continue;
            assert(layer.deg[a] < 4 && layer.deg[b] < 4);
            layer.adj[a][layer.deg[a]++] = {i, j, e};
            layer.adj[b][layer.deg[b]++] = {i, j, e};
        }
        for (int k = 1; k <= 6; ++k) if (sizes[k]) {
            --sizes[k];
            // Rotate and relabel so the first layer contains slots 0,1.
            layer.chosen[0] = {0, 1, 3};
            bool found = match(layer, d, budget, d ? all : all ^ 3, 12 - 2*k, d ? 0 : 1);
            ++sizes[k];
            if (found) return true;
        }
        return false;
    }

    bool test(const std::array<int, 7>& profile, int raw) {
        for (int k = 6; k; --k) {
            sizes[k] = profile[k];
            layers += sizes[k];
            for (int i = 0; i < sizes[k]; ++i) std::printf("%d", k);
        }
        for (int i = 0; i < 12; ++i) {
            slot[i] = slot[i + 12] = i;
            missing[i] = 11;
        }
        bool found = visit(0, raw - target);
        std::printf(" raw=%d %s prefixes", raw, found ? "SURVIVED" : "EMPTY");
        for (int i = 0; i <= layers; ++i) std::printf(" %lld", prefixes[i]);
        std::puts("");
        std::fflush(stdout);
        return found;
    }
};

int cases = 0;
bool profiles(int left, int cap, int raw, std::array<int, 7>& profile) {
    if (2*raw + left*(cap - 1) < 2*target) return false;
    if (!left) {
        ++cases;
        Sweep sweep;
        return sweep.test(profile, raw);
    }
    for (int k = std::min(left, cap); k; --k) {
        ++profile[k];
        if (profiles(left - k, k, raw + k*(k-1)/2, profile)) return true;
        --profile[k];
    }
    return false;
}
}
int main() {
    std::array<int, 7> profile{};
    if (profiles(66, 6, 0, profile)) return 1;
    std::printf("All %d profiles excluded. At most %d supports.\n", cases, target - 1);
    return cases != 13;
}
