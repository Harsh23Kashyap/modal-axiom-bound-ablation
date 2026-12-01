import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import cohort  # noqa: E402
import run_extension  # noqa: E402


def test_cohort_is_14_and_disjoint_from_dev_slice():
    assert len(cohort.COHORT) == 14 and len(set(cohort.COHORT)) == 14
    assert not set(cohort.COHORT) & set(cohort.DEV_SLICE)


def test_sign_test_values():
    assert abs(cohort.sign_test_two_sided(6, 0) - 0.03125) < 1e-12
    assert abs(cohort.sign_test_two_sided(5, 0) - 0.0625) < 1e-12
    assert cohort.sign_test_two_sided(0, 0) == 1.0


def _arm(complete, good):
    return {l: (complete, good) for l in cohort.COHORT}


def test_decide_tie_supported_inconclusive_contradicted():
    assert cohort.decide(_arm(True, 2), _arm(True, 2))["verdict"] == "tie"
    ctrl = _arm(True, 2)
    treat = dict(ctrl)
    for l in cohort.COHORT[:6]:
        treat[l] = (False, 1)
    assert cohort.decide(ctrl, treat)["verdict"] == "supported"
    treat_nomech = dict(treat)
    treat_nomech[cohort.COHORT[0]] = (False, 2)
    assert cohort.decide(ctrl, treat_nomech)["verdict"] == "inconclusive"
    treat5 = dict(ctrl)
    for l in cohort.COHORT[:5]:
        treat5[l] = (False, 1)
    assert cohort.decide(ctrl, treat5)["verdict"] == "inconclusive"
    assert cohort.decide(_arm(False, 1), _arm(True, 1))["verdict"] == "contradicted"


def test_preflight_refuses_without_seal_and_unknown_arm():
    with tempfile.TemporaryDirectory() as d:
        assert any("no seal" in p for p in run_extension.preflight("control", pkg=d))
    assert any("unknown arm" in p for p in run_extension.preflight("nope"))


def test_preflight_refuses_existing_run_dir(monkeypatch):
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "results"))
        open(os.path.join(d, "results/freeze.json"), "w").write("{}")
        monkeypatch.setattr(run_extension.integrity, "check_seal", lambda pkg: [])
        monkeypatch.setattr(cohort, "run_dir", lambda arm: d)
        assert any("refusing to overwrite" in p for p in run_extension.preflight("control", pkg=d))
