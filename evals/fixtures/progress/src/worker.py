"""Pipeline de uma mídia: decode, detect, recognize, annotate."""

STAGES = ("decode", "detect", "recognize", "annotate")


def run_media(path, device="cuda"):
    timings = {}
    for stage in STAGES:
        timings[stage] = _stage(stage, path, device)
    timings["total"] = sum(timings[s] for s in STAGES)
    return timings


def _stage(stage, path, device):
    raise NotImplementedError(stage)
