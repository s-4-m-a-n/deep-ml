import numpy as np

def masked_ce_loss(logits: np.ndarray, targets: np.ndarray, mask: np.ndarray) -> float:
    """
    Compute mean cross-entropy loss over masked (response) positions only.

    Args:
        logits: (seq_len, vocab_size) array of unnormalized scores.
        targets: (seq_len,) array of integer target token ids.
        mask: (seq_len,) boolean array; True = include in loss.

    Returns:
        Mean cross-entropy over positions where mask is True (float).
    """
    if not np.any(mask):
        return 0.0
        
    max_logits = np.max(logits, axis=1, keepdims=True)
    log_sum_exp = max_logits + np.log(np.sum(np.exp(logits-max_logits), axis=1, keepdims=True))

    log_probs = logits - log_sum_exp
    target_log_probs = log_probs[np.arange(len(targets)), targets]

    nll = - target_log_probs
    mask_nll = nll[mask]

    return float(np.mean(mask_nll))

