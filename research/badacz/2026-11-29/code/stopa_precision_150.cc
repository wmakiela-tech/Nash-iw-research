// PREREG_150: C++ replica of research/mech-s11/2026-11-25/code/stopa_pythia_stage1.py (energy residual only).
// Usage: stopa_precision_150 <xmldoc> <up|gluon> <w 0|1> <index 0..5> <out.csv>
#include "Pythia8/Pythia.h"
#include <cstdio>
#include <cmath>
#include <string>
#include <vector>
using namespace Pythia8;
int main(int argc, char* argv[]) {
  if (argc != 6) return 64;
  std::string xml = argv[1], prim = argv[2];
  int w = std::atoi(argv[3]), index = std::atoi(argv[4]);
  const double EN[6] = {1e4, 3e4, 1e5, 3e5, 1e6, 2e6};
  double E = EN[index];
  int seed = 110000 + 10000 * (prim == "gluon") + 1000 * w + index;
  Pythia py(xml, false);
  char buf[128];
  std::vector<std::string> s = {"Beams:idA = 11", "Beams:idB = -11", "PhaseSpace:pTHatMin = 0.",
    "PartonLevel:ISR = off", "PDF:lepton = off"};
  std::snprintf(buf, sizeof buf, "Beams:eCM = %d", (int)(2 * E)); s.push_back(buf);
  s.push_back("Random:setSeed = on");
  std::snprintf(buf, sizeof buf, "Random:seed = %d", seed); s.push_back(buf);
  s.push_back(std::string("TimeShower:weakShower = ") + (w ? "on" : "off"));
  for (const char* x : {"Next:numberCount = 0", "Next:numberShowEvent = 0", "Next:numberShowProcess = 0", "Next:numberShowInfo = 0"}) s.push_back(x);
  if (prim == "up") { s.push_back("WeakSingleBoson:ffbar2ffbar(s:gmZ) = on"); s.push_back("23:onMode = off"); s.push_back("23:onIfAny = 2"); }
  else { s.push_back("HiggsSM:ffbar2H = on"); s.push_back("25:onMode = off"); s.push_back("25:onIfAny = 21"); }
  for (auto& x : s) if (!py.readString(x)) { std::fprintf(stderr, "bad setting %s\n", x.c_str()); return 65; }
  for (int id : {211, 321, 130, 13, 2112}) if (py.particleData.mayDecay(id)) return 66;
  if (!py.init()) return 67;
  FILE* f = std::fopen(argv[5], "w");
  std::fprintf(f, "attempt,accepted,hard_size,Efinal_over_2E\n");
  int accepted = 0, failed = 0, rejected = 0;
  for (int attempt = 1; attempt <= 20000; ++attempt) {
    if (!py.next()) { ++failed; continue; }
    Event& ev = py.event;
    std::vector<int> hard;
    for (int k = 0; k < ev.size(); ++k) if (ev[k].status() == -23) hard.push_back(ev[k].id());
    bool ok = !hard.empty();
    for (int id : hard) ok = ok && (prim == "up" ? std::abs(id) == 2 : id == 21);
    if (!ok) { ++rejected; continue; }
    double energy = 0.;
    for (int k = 0; k < ev.size(); ++k) if (ev[k].isFinal()) energy += ev[k].e();
    ++accepted;
    std::fprintf(f, "%d,%d,%zu,%.17g\n", attempt, accepted, hard.size(), energy / (2 * E));
    if (accepted == 2000) break;
  }
  std::fclose(f);
  std::printf("%s_w%d_e%d accepted=%d failed=%d rejected=%d\n", prim.c_str(), w, index, accepted, failed, rejected);
  return accepted == 2000 ? 0 : 68;
}
