"""Excerpt, shortened: only winners of stage 1 are tested on unseen data.

Stage 1 searches on an earlier period. Stage 2 repeats the best candidates on
later data that played no part in the selection. This exposes strategies that
were only fitted to the past.
"""


def generate_stage2_jobs(top_performers, unseen_from, unseen_to):
    jobs = []
    for run in top_performers:
        spec = load_saved_spec(run["snapshot_dir"])    # exactly the version that was tested
        if spec is None:
            continue
        jobs.append({
            "spec": spec,
            "symbol": run["symbol"],
            "period": run["period"],
            "from_date": unseen_from,
            "to_date": unseen_to,
            "parent": run["run_id"],                   # stage 2 stays traceable to stage 1
        })
    return jobs
