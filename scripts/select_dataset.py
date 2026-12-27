import os
import shutil
import subprocess
import tempfile
from pathlib import Path

DATASET_ROOT = Path("/datasets/codeflaws")
OUTPUT_ROOT = Path("/exp_data/selected_80")
TARGET_COUNT = 80

def run_cmd(cmd, cwd, stdin_data=None, timeout=5):
    try:
        res = subprocess.run(
            cmd, cwd=cwd, input=stdin_data,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=timeout
        )
        return res.returncode, res.stdout
    except subprocess.TimeoutExpired:
        return -1, b""

def process_problem(prob_dir: Path, tmp_dir: Path) -> bool:
    name = prob_dir.name
    if "-bug-" not in name:
        return False
    prefix, ids = name.split("-bug-", 1)
    if "-" not in ids:
        return False
    acc_id = ids.split("-", 1)[1]
    acc_c = prob_dir / f"{prefix}-{acc_id}.c"
    if not acc_c.exists():
        return False

    # 作業用ディレクトリを初期化
    for item in tmp_dir.iterdir():
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()

    shutil.copy2(acc_c, tmp_dir / "orig.c")

    # 1. 元コードコンパイル -> IR -> デコンパイル -> 再コンパイル
    if run_cmd(["clang", "orig.c", "-o", "orig.out", "-lm"], tmp_dir)[0] != 0:
        return False
    if run_cmd(["clang", "-O0", "-S", "-emit-llvm", "orig.c", "-o", "orig.ll"], tmp_dir)[0] != 0:
        return False
    if run_cmd(["llvm-cbe", "orig.ll", "-o", "decomp.c"], tmp_dir)[0] != 0:
        return False
    if run_cmd(["clang", "-w", "decomp.c", "-o", "decomp.out", "-lm"], tmp_dir)[0] != 0:
        return False

    # 2. 制御構造（goto）が含まれているか確認（6要件すべてを評価するため）
    decomp_text = (tmp_dir / "decomp.c").read_text(errors="ignore")
    if "goto " not in decomp_text:
        return False

    # 3. テストケース収集と全件一致確認
    inputs = sorted([
        p for p in prob_dir.iterdir()
        if p.is_file() and (p.name.startswith("input-") or p.name.startswith("heldout-input-"))
    ])
    if len(inputs) < 5:
        return False

    for inp in inputs:
        data = inp.read_bytes()
        rc1, out1 = run_cmd(["./orig.out"], tmp_dir, stdin_data=data)
        rc2, out2 = run_cmd(["./decomp.out"], tmp_dir, stdin_data=data)
        if rc1 != 0 or rc2 != 0 or out1 != out2:
            return False

    # 4. 条件を満たした問題をEドライブへ保存（元コード・IR・デコンパイル後・テストケース一式）
    dest = OUTPUT_ROOT / name
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(tmp_dir / "orig.c", dest / "orig.c")
    shutil.copy2(tmp_dir / "orig.ll", dest / "orig.ll")
    shutil.copy2(tmp_dir / "decomp.c", dest / "decomp.c")
    for p in prob_dir.iterdir():
        if p.is_file() and (
            p.name.startswith("input-") or p.name.startswith("output-") or
            p.name.startswith("heldout-input-") or p.name.startswith("heldout-output-")
        ):
            shutil.copy2(p, dest / p.name)
    return True

def main():
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    all_dirs = sorted([d for d in DATASET_ROOT.iterdir() if d.is_dir() and "-bug-" in d.name])
    selected = []

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        for idx, d in enumerate(all_dirs, 1):
            if process_problem(d, tmp_path):
                selected.append(d.name)
                print(f"[{len(selected)}/{TARGET_COUNT}] Selected: {d.name} (checked {idx})")
                if len(selected) >= TARGET_COUNT:
                    break

    list_file = Path("/workspace/docs/selected_dataset_80.txt")
    list_file.write_text("\n".join(selected) + "\n")
    print(f"\n完了: {len(selected)} 件を {OUTPUT_ROOT} に保存し、一覧を {list_file} に記録しました。")

if __name__ == "__main__":
    main()
