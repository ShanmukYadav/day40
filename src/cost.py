def compute_cost(fp, fn, cost_fp=1, cost_fn=5):
    return fp * cost_fp + fn * cost_fn
