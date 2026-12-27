import subprocess
import sys
from pathlib import Path

def run_binary(bin_path: Path, stdin_data: bytes, timeout: float = 2.0):
    try:
        res = subprocess.run(
            [str(bin_path)],
            input=stdin_data,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
        )
        return res.returncode, res.stdout
    except subprocess.TimeoutExpired:
        return -1, b"TIMEOUT"

def evaluate_group(orig_bin: Path, target_bin: Path, input_files: list[Path]):
    passed = 0
    failed_names = []
    for inp in input_files:
        data = inp.read_bytes()
        rc1, out1 = run_binary(orig_bin, data)
        rc2, out2 = run_binary(target_bin, data)
        if rc1 == 0 and rc2 == 0 and out1 == out2:
            passed += 1
        else:
            failed_names.append(inp.name)
    return passed, len(input_files), failed_names

def main():
    if len(sys.argv) < 4:
        print("使い方: python3 動作一致テスト.py <変換前実行ファイル> <変換後実行ファイル> <テストデータフォルダ>")
        sys.exit(1)

    orig_bin = Path(sys.argv[1]).resolve()
    target_bin = Path(sys.argv[2]).resolve()
    test_dir = Path(sys.argv[3]).resolve()

    normal_inputs = sorted([p for p in test_dir.iterdir() if p.is_file() and p.name.startswith("input-")])
    heldout_inputs = sorted([p for p in test_dir.iterdir() if p.is_file() and p.name.startswith("heldout-input-")])

    n_ok, n_total, n_ng = evaluate_group(orig_bin, target_bin, normal_inputs)
    h_ok, h_total, h_ng = evaluate_group(orig_bin, target_bin, heldout_inputs)

    total_ok = n_ok + h_ok
    total_all = n_total + h_total

    n_rate = (n_ok / n_total * 100) if n_total > 0 else 0.0
    h_rate = (h_ok / h_total * 100) if h_total > 0 else 0.0
    total_rate = (total_ok / total_all * 100) if total_all > 0 else 0.0

    print("=== 動作の保持（テスト結果の一致率） ===")
    print(f"- 通常テスト (input-*):         {n_ok} / {n_total} 一致 ({n_rate:.1f}%)")
    print(f"- 分離テスト (heldout-input-*): {h_ok} / {h_total} 一致 ({h_rate:.1f}%)")
    print(f"- 総合一致率:                   {total_ok} / {total_all} 一致 ({total_rate:.1f}%)")

    if n_ng or h_ng:
        print(f"- 不一致となったテストケース: {', '.join(n_ng + h_ng)}")

if __name__ == "__main__":
    main()
