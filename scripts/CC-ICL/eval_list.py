#!/usr/bin/env python3

import json
import argparse
from pathlib import Path
from typing import Union, Dict, List, Any


good_type = {
    'bottle': ['contamination'],
    'cable': ['bent_wire', 'poke_insulation'],
    'capsule': ['scratch', 'faulty_imprint', 'squeeze'],
    'carpet': ['color', 'thread'],
    'grid': ['glue', 'thread'],
    'hazelnut': ['print'],
    'transistor': ['misplaced'],
    'leather': ['color', 'glue'],
    'metal_nut': ['scratch', 'color'],
    'pill': ['color', 'scratch', 'faulty_imprint'],
    'screw': ['scratch_head', 'scratch_neck'],
    'tile': ['glue_strip', 'rough', 'oil', 'gray_stroke'],
    'wood': ['scratch', 'color', 'liquid'],
    'zipper': ['fabric_interior', 'fabric_border', 'rough'],

    'abdomen': ['post_op', 'urolithiasis', 'gallstone'],
    'lung': ['Nodule', 'Bronchiectasis', 'Airspace_opacity'],
    'ankle foot': ['post_op', 'Plantar_plate_tear', 'atfl_pathology', 'cfl_pathology'],
    'brain': ['white_matter_changes', 'focal_flair_hyper'],
    'hip': ['post_op', 'abductor_pathology_', 'hematoma'],
    'knee': ['post_operative_acl', 'fcl_pathology', 'muscle_strain'],
    'shoulder': ['post_op', 'ghj_oa', 'biceps_pathology'],
    'spine': ['cystic_lesions', 'disc_pathology', 'facet_arthropathy'],

    'video': ['Jaywalking', 'Scuffle', 'Stealing', 'Vandalism', 'Arrest']
}


def load_data(file_path: str) -> List[Dict[str, Any]]:
    path = Path(file_path)
    if path.suffix == '.jsonl':
        data = []
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    data.append(json.loads(line))
        return data

    elif path.suffix == '.json':
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if isinstance(data, dict):
            return [data]
        return data

    else:
        raise ValueError(f"Unsupported file format: {path.suffix}")


def preprocess_text(text: str) -> str:
    import string
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = ' '.join(text.split())
    return text


def exact_match_AB(pred: Union[str, List[str]], gt: Union[str, List[str]]) -> bool:
    def normalize(x):
        if isinstance(x, list):
            return [preprocess_text(i.strip()) for i in x]
        else:
            return preprocess_text(x.strip())

    pred_norm = normalize(pred)
    gt_norm = normalize(gt)

    if isinstance(pred_norm, str) and isinstance(gt_norm, str):
        return pred_norm == gt_norm

    if isinstance(pred_norm, list) and isinstance(gt_norm, list):
        if len(pred_norm) != len(gt_norm):
            return False
        return all(p == g for p, g in zip(pred_norm, gt_norm))

    return False


def evaluate(pred_paths: List[str], gt_paths: List[str]):
    assert len(pred_paths) == len(gt_paths), \
        "pred_paths and gt_paths must have the same length"

    print("Loading predictions...")
    all_predictions = [load_data(p) for p in pred_paths]

    print("Loading ground truths...")
    all_ground_truths = [load_data(p) for p in gt_paths]

    num_sets = len(all_predictions)
    num_samples = len(all_predictions[0])

    # Consistency checks
    for k in range(num_sets):
        assert len(all_predictions[k]) == num_samples, \
            f"pred[{k}] has inconsistent sample count"
        assert len(all_ground_truths[k]) == num_samples, \
            f"gt[{k}] has inconsistent sample count"

    total = 0
    correct = 0

    category_stats = {}
    defect_type_stats = {}
    good_other_stats = {}
    stability_detail_stats = {}  # Fine-grained stability stats
    # Global response pattern stats
    global_response_pattern_stats = {
        ("yes", "yes"): 0,
        ("yes", "no"): 0,
        ("no", "yes"): 0,
        ("no", "no"): 0,
    }

    print("\nStarting evaluation (AND logic)...")
    for i in range(num_samples):
        # sample-level gt (default: first set)
        gt_item0 = all_ground_truths[0][i]
        category = gt_item0.get('category', 'unknown')
        defect_type = gt_item0.get('defect_type', 'unknown')

        # ===== Global response pattern stats =====
        # Assume num_sets == 2
        if num_sets == 2:
            if category in good_type and defect_type in good_type[category]:
                r0 = preprocess_text(str(all_predictions[0][i]['response']).strip())
                r1 = preprocess_text(str(all_predictions[1][i]['response']).strip())
                pattern = (r0, r1)

                if pattern in global_response_pattern_stats:
                    global_response_pattern_stats[pattern] += 1

        # AND logic: all paths must match
        is_correct = True
        for k in range(num_sets):
            pred_item = all_predictions[k][i]
            gt_item = all_ground_truths[k][i]

            if not exact_match_AB(pred_item['response'], gt_item['gt']):
                is_correct = False
                break

        # good / other
        if category in good_type and defect_type in good_type[category]:
            go_type = "flexibility"
        else:
            go_type = "stability"

        # Determine stability subtype (all yes / all no)
        stability_subtype = None
        if go_type == "stability":
            # Check whether all gts are yes or all are no
            all_gts = []
            for k in range(num_sets):
                gt_item = all_ground_truths[k][i]
                gt_value = preprocess_text(str(gt_item['gt']).strip())
                all_gts.append(gt_value)

            if all(gt == "yes" for gt in all_gts):
                stability_subtype = "all_yes"
            elif all(gt == "no" for gt in all_gts):
                stability_subtype = "all_no"
            else:
                stability_subtype = "mixed"

        # overall
        total += 1
        if is_correct:
            correct += 1

        # category
        category_stats.setdefault(category, {"total": 0, "correct": 0})
        category_stats[category]["total"] += 1
        if is_correct:
            category_stats[category]["correct"] += 1

        # good / other
        good_other_stats.setdefault(
            category,
            {
                "flexibility": {"total": 0, "correct": 0},
                "stability": {"total": 0, "correct": 0},
            }
        )
        good_other_stats[category][go_type]["total"] += 1
        if is_correct:
            good_other_stats[category][go_type]["correct"] += 1

        # Fine-grained stability stats
        if go_type == "stability" and stability_subtype:
            stability_detail_stats.setdefault(
                category,
                {
                    "all_yes": {"total": 0, "correct": 0},
                    "all_no": {"total": 0, "correct": 0},
                    "mixed": {"total": 0, "correct": 0},
                }
            )
            stability_detail_stats[category][stability_subtype]["total"] += 1
            if is_correct:
                stability_detail_stats[category][stability_subtype]["correct"] += 1

        # defect type
        defect_type_stats.setdefault(category, {})
        defect_type_stats[category].setdefault(
            defect_type, {"total": 0, "correct": 0}
        )
        defect_type_stats[category][defect_type]["total"] += 1
        if is_correct:
            defect_type_stats[category][defect_type]["correct"] += 1

    # ===== Output =====
    print("\n" + "=" * 60)
    print("Overall accuracy:")
    print(f"  {correct}/{total} = {correct / total:.4f} ({correct / total * 100:.2f}%)")

    print("\n" + "=" * 60)
    print("Stats by Category:")
    for category in sorted(category_stats.keys()):
        s = category_stats[category]
        acc = s["correct"] / s["total"]
        print(f"  {category}: {s['correct']}/{s['total']} = {acc:.4f} ({acc * 100:.2f}%)")

    print("\n" + "=" * 60)
    print("Stats by Defect Type:")
    for category in sorted(defect_type_stats.keys()):
        print(f"\n  [{category}]")
        for defect_type in sorted(defect_type_stats[category].keys()):
            s = defect_type_stats[category][defect_type]
            acc = s["correct"] / s["total"]
            print(f"    {defect_type}: {s['correct']}/{s['total']} = {acc:.4f} ({acc * 100:.2f}%)")

    print("\n" + "=" * 60)
    print("Stats by flexibility / stability:")
    for category in sorted(good_other_stats.keys()):
        print(f"\n  [{category}]")
        for t in ["flexibility", "stability"]:
            s = good_other_stats[category][t]
            acc = s["correct"] / s["total"] if s["total"] > 0 else 0
            print(f"    {t}: {s['correct']}/{s['total']} = {acc:.4f} ({acc * 100:.2f}%)")

    print("\n" + "=" * 60)
    print("Fine-grained stability stats (all_yes / all_no / mixed):")
    for category in sorted(stability_detail_stats.keys()):
        print(f"\n  [{category}]")
        for subtype in ["all_yes", "all_no", "mixed"]:
            s = stability_detail_stats[category][subtype]
            if s["total"] > 0:
                acc = s["correct"] / s["total"]
                print(f"    {subtype}: {s['correct']}/{s['total']} = {acc:.4f} ({acc * 100:.2f}%)")

    global_good_total = 0
    global_other_total = 0
    global_good_correct = 0
    global_other_correct = 0

    for category, stats in good_other_stats.items():
        global_good_total += stats["flexibility"]["total"]
        global_other_total += stats["stability"]["total"]
        global_good_correct += stats["flexibility"]["correct"]
        global_other_correct += stats["stability"]["correct"]

    print("\n" + "=" * 60)
    print("Aggregated flexibility / stability stats across all Categories:")

    total_all = global_good_total + global_other_total
    if total_all > 0:
        print(
            f"  Count ratio: flexibility : stability = "
            f"{global_good_total} : {global_other_total} "
            f"({global_good_total / total_all * 100:.2f}% : "
            f"{global_other_total / total_all * 100:.2f}%)"
        )
    if global_good_total > 0:
        print(
            f"  flexibility accuracy: "
            f"{global_good_correct}/{global_good_total} = "
            f"{global_good_correct / global_good_total:.4f} "
            f"({global_good_correct / global_good_total * 100:.2f}%)"
        )

    if global_other_total > 0:
        print(
            f"  stability accuracy: "
            f"{global_other_correct}/{global_other_total} = "
            f"{global_other_correct / global_other_total:.4f} "
            f"({global_other_correct / global_other_total * 100:.2f}%)"
        )

    # Global fine-grained stability stats
    global_all_yes_total = 0
    global_all_yes_correct = 0
    global_all_no_total = 0
    global_all_no_correct = 0
    global_mixed_total = 0
    global_mixed_correct = 0

    for category, stats in stability_detail_stats.items():
        global_all_yes_total += stats["all_yes"]["total"]
        global_all_yes_correct += stats["all_yes"]["correct"]
        global_all_no_total += stats["all_no"]["total"]
        global_all_no_correct += stats["all_no"]["correct"]
        global_mixed_total += stats["mixed"]["total"]
        global_mixed_correct += stats["mixed"]["correct"]

    print("\n" + "=" * 60)
    print("Aggregated fine-grained stability stats across all Categories:")

    stability_total = global_all_yes_total + global_all_no_total + global_mixed_total
    if stability_total > 0:
        print(
            f"  Count ratio: all_yes : all_no : mixed = "
            f"{global_all_yes_total} : {global_all_no_total} : {global_mixed_total} "
            f"({global_all_yes_total / stability_total * 100:.2f}% : "
            f"{global_all_no_total / stability_total * 100:.2f}% : "
            f"{global_mixed_total / stability_total * 100:.2f}%)"
        )

    if global_all_yes_total > 0:
        print(
            f"  all_yes accuracy: "
            f"{global_all_yes_correct}/{global_all_yes_total} = "
            f"{global_all_yes_correct / global_all_yes_total:.4f} "
            f"({global_all_yes_correct / global_all_yes_total * 100:.2f}%)"
        )

    if global_all_no_total > 0:
        print(
            f"  all_no accuracy: "
            f"{global_all_no_correct}/{global_all_no_total} = "
            f"{global_all_no_correct / global_all_no_total:.4f} "
            f"({global_all_no_correct / global_all_no_total * 100:.2f}%)"
        )

    if global_mixed_total > 0:
        print(
            f"  mixed accuracy: "
            f"{global_mixed_correct}/{global_mixed_total} = "
            f"{global_mixed_correct / global_mixed_total:.4f} "
            f"({global_mixed_correct / global_mixed_total * 100:.2f}%)"
        )

    print("\n" + "=" * 60)
    print("Global Response pattern distribution "
          "([yes,yes] / [yes,no] / [no,yes] / [no,no]):")

    total_resp = sum(global_response_pattern_stats.values())
    for pattern in [("yes", "yes"), ("yes", "no"), ("no", "yes"), ("no", "no")]:
        cnt = global_response_pattern_stats[pattern]
        ratio = cnt / total_resp * 100 if total_resp > 0 else 0
        print(
            f"  {list(pattern)}: {cnt} "
            f"({ratio:.2f}%)"
        )

    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Exact Match AND-eval (multi-pred / multi-gt)"
    )
    parser.add_argument('--pred', type=str, nargs='+', required=True,
                        help='Prediction result paths (multiple supported)')
    parser.add_argument(
        '--gt',
        type=str,
        nargs='+',
        required=True,
        help='Ground-truth paths (multiple supported; must correspond 1:1 with pred)')

    args = parser.parse_args()

    evaluate(args.pred, args.gt)


if __name__ == '__main__':
    main()
