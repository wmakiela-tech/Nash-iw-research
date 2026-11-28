#!/usr/bin/env python3
"""PREREG_150 PATCH_B (+A1): long-double beta/gamma in five PYTHIA 8.318 boost routines (src/Basics.cc).
Usage: python3 patch_basics_150.py <path/to/Basics.cc>  (edits in place; asserts exact matches)."""
import sys
p = sys.argv[1]
s = open(p).read()
old_vec = """  if (abs(pIn.tt) < Vec4::TINY) return;
  double betaX = pIn.xx / pIn.tt;
  double betaY = pIn.yy / pIn.tt;
  double betaZ = pIn.zz / pIn.tt;
  double beta2 = betaX*betaX + betaY*betaY + betaZ*betaZ;
  if (beta2 >= 1.) return;
  double gamma = 1. / sqrt(1. - beta2);
  double prod1 = betaX * xx + betaY * yy + betaZ * zz;
  double prod2 = gamma * (gamma * prod1 / (1. + gamma) + tt);
  xx          += prod2 * betaX;
  yy          += prod2 * betaY;
  zz          += prod2 * betaZ;
  tt           = gamma * (tt + prod1);
"""
new_vec = """  if (abs(pIn.tt) < Vec4::TINY) return;
  long double betaX = (long double)pIn.xx / (long double)pIn.tt;
  long double betaY = (long double)pIn.yy / (long double)pIn.tt;
  long double betaZ = (long double)pIn.zz / (long double)pIn.tt;
  long double beta2 = betaX*betaX + betaY*betaY + betaZ*betaZ;
  if (beta2 >= 1.L) return;
  long double gamma = 1.L / sqrtl(1.L - beta2);
  long double prod1 = betaX * xx + betaY * yy + betaZ * zz;
  long double prod2 = gamma * (gamma * prod1 / (1.L + gamma) + tt);
  xx           = (double)(xx + prod2 * betaX);
  yy           = (double)(yy + prod2 * betaY);
  zz           = (double)(zz + prod2 * betaZ);
  tt           = (double)(gamma * (tt + prod1));
"""
assert s.count(old_vec) == 1, "Vec4::bst(const Vec4&) not matched"
s = s.replace(old_vec, new_vec)
old_back = """  if (abs(pIn.tt) < Vec4::TINY) return;
  const double betaX = -pIn.xx / pIn.tt;
  const double betaY = -pIn.yy / pIn.tt;
  const double betaZ = -pIn.zz / pIn.tt;
  const double beta2 = betaX*betaX + betaY*betaY + betaZ*betaZ;
  if (beta2 >= 1.) return;
  const double gamma = 1. / sqrt(1. - beta2);
  const double prod1 = betaX * xx + betaY * yy + betaZ * zz;
  const double prod2 = gamma * (gamma * prod1 / (1. + gamma) + tt);
  xx          += prod2 * betaX;
  yy          += prod2 * betaY;
  zz          += prod2 * betaZ;
  tt           = gamma * (tt + prod1);
"""
new_back = """  if (abs(pIn.tt) < Vec4::TINY) return;
  const long double betaX = -(long double)pIn.xx / (long double)pIn.tt;
  const long double betaY = -(long double)pIn.yy / (long double)pIn.tt;
  const long double betaZ = -(long double)pIn.zz / (long double)pIn.tt;
  const long double beta2 = betaX*betaX + betaY*betaY + betaZ*betaZ;
  if (beta2 >= 1.L) return;
  const long double gamma = 1.L / sqrtl(1.L - beta2);
  const long double prod1 = betaX * xx + betaY * yy + betaZ * zz;
  const long double prod2 = gamma * (gamma * prod1 / (1.L + gamma) + tt);
  xx           = (double)(xx + prod2 * betaX);
  yy           = (double)(yy + prod2 * betaY);
  zz           = (double)(zz + prod2 * betaZ);
  tt           = (double)(gamma * (tt + prod1));
"""
assert s.count(old_back) == 1, "Vec4::bstback(const Vec4&) not matched"
s = s.replace(old_back, new_back)
old_rb = """  double gm = (gamma < 1.) ? 1. / sqrt( max( TINY, 1. - betaX*betaX
    - betaY*betaY - betaZ*betaZ ) ) : gamma;
  double gf = gm*gm / (1. + gm);"""
new_rb = """  long double gmL = (gamma < 1.) ? 1.L / sqrtl( std::max( (long double)TINY, 1.L
    - (long double)betaX*betaX - (long double)betaY*betaY
    - (long double)betaZ*betaZ ) ) : (long double)gamma;
  double gm = (double)gmL;
  double gf = (double)(gmL*gmL / (1.L + gmL));"""
assert s.count(old_rb) == 1, "RotBstMatrix::bst not matched"
s = s.replace(old_rb, new_rb)
old_rbv = """void RotBstMatrix::bst(const Vec4& p) {
  double betaX = p.px() / p.e();
  double betaY = p.py() / p.e();
  double betaZ = p.pz() / p.e();
  bst(betaX, betaY, betaZ);
}"""
new_rbv = """void RotBstMatrix::bst(const Vec4& p) {
  double betaX = p.px() / p.e();
  double betaY = p.py() / p.e();
  double betaZ = p.pz() / p.e();
  long double eL = p.e(), pxL = p.px(), pyL = p.py(), pzL = p.pz();
  long double m2L = eL*eL - pxL*pxL - pyL*pyL - pzL*pzL;
  if (m2L > 0.L) bst(betaX, betaY, betaZ, (double)(eL / sqrtl(m2L)));
  else bst(betaX, betaY, betaZ);
}"""
assert s.count(old_rbv) == 1, "RotBstMatrix::bst(const Vec4&) not matched"
s = s.replace(old_rbv, new_rbv)
old_rbb = """void RotBstMatrix::bstback(const Vec4& p) {
  double betaX = -p.px() / p.e();
  double betaY = -p.py() / p.e();
  double betaZ = -p.pz() / p.e();
  bst(betaX, betaY, betaZ);
}"""
new_rbb = """void RotBstMatrix::bstback(const Vec4& p) {
  double betaX = -p.px() / p.e();
  double betaY = -p.py() / p.e();
  double betaZ = -p.pz() / p.e();
  long double eL = p.e(), pxL = p.px(), pyL = p.py(), pzL = p.pz();
  long double m2L = eL*eL - pxL*pxL - pyL*pyL - pzL*pzL;
  if (m2L > 0.L) bst(betaX, betaY, betaZ, (double)(eL / sqrtl(m2L)));
  else bst(betaX, betaY, betaZ);
}"""
assert s.count(old_rbb) == 1, "RotBstMatrix::bstback(const Vec4&) not matched"
s = s.replace(old_rbb, new_rbb)
open(p, "w").write(s)
print("PATCH_B applied:", p)
