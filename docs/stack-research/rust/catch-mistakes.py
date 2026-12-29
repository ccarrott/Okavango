# The mistakes from ../catch-mistakes.py, in Rust. Run: python3 catch-mistakes.py (needs cargo and clippy).
# "Provider's answer not checked" is left out: the one-line serde version still checks while running.
# The clean version must pass first. A mistake counts as caught only if the command then fails.
import os
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
CARGO_TOML = """[package]
name = "lab"
version = "0.1.0"
edition = "2024"

[dependencies]
serde = { version = "1", features = ["derive"] }
serde_json = "1"
reqwest = { version = "0.13", features = ["json"] }
"""
UNKNOWN = """let Some(customer) = self.customers.get(&result.reference) else {
            return Err("unknown customer".into());
        };"""
MISTAKES = [
    ("misspelt field", "describe(result.status).to_owned", "describe(result.statu).to_owned"),
    ("forgotten status", '        Status::Review => "needs a person",\n', ""),
    ("missing customer not checked", UNKNOWN, "let customer = self.customers.get(&result.reference);"),
    ("ID number sent as a number", 'let id_number = "0000000000000";', "let id_number = 1_234_567_890_123_u64;"),
    ("failed delivery ignored", "deliver(&customer.webhook, &result).await?;", "deliver(&customer.webhook, &result).await;"),
    ("required field left out", "reference: result.reference.clone(), status: Status::Block", "reference: result.reference.clone()"),
    ("status that does not exist", "status: Status::Block };", "status: Status::Blocked };"),
    ("ID number and reference swapped", "submit(id_number, &result.reference)", "submit(&result.reference, id_number)"),
]
CHECKS = {
    "compiler": (["check"], {}),
    "warnings as errors": (["check"], {"RUSTFLAGS": "-Dwarnings"}),
    "clippy pedantic": (["clippy", "--", "-Dwarnings", "-Wclippy::pedantic"], {}),
}

source = (HERE / "mistakes" / "clean.rs").read_text(encoding="utf-8")
with tempfile.TemporaryDirectory() as tmp:
    lab = pathlib.Path(tmp)
    (lab / "src").mkdir()
    (lab / "Cargo.toml").write_text(CARGO_TOML, encoding="utf-8")

    def passes(code):
        (lab / "src" / "lib.rs").write_text(code, encoding="utf-8")
        results = {}
        for name, (args, env) in CHECKS.items():
            run = subprocess.run(
                ["cargo", args[0], "-q", *args[1:]],
                cwd=lab,
                # One build folder per check, so changed flags do not rebuild everything.
                env={**os.environ, **env, "CARGO_TARGET_DIR": str(lab / name.replace(" ", "-"))},
                capture_output=True,
                text=True,
            )
            results[name] = (run.returncode == 0, run.stderr)
        return results

    for name, (ok, log) in passes(source).items():
        if not ok:
            sys.exit(f"clean version fails '{name}', so the results would mean nothing\n{log[-1500:]}")
    totals = dict.fromkeys(CHECKS, 0)
    for label, old, new in MISTAKES:
        assert source.count(old) == 1, label
        row = passes(source.replace(old, new))
        for name, (ok, _) in row.items():
            totals[name] += not ok
        print(f"{label:34}", "  ".join(f"{n}: {'MISSED' if ok else 'caught'}" for n, (ok, _) in row.items()))
    for name, total in totals.items():
        print(f"{name}: {total} of {len(MISTAKES)}")
