"""Read separate final-analysis inputs and write numerical results to a new run."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys
import numpy as np
import pandas as pd
import scipy
from .statistics import run_comparisons
from . import transforms as tx


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def execute(task, frame):
    kind = task['kind']
    if kind == 'long_table':
        out = frame.copy()
    elif kind == 'ratios':
        out = tx.ratios(frame, task)
    elif kind == 'region_normalize':
        out = tx.region_normalize(frame, task['control'])
    elif kind == 'sleep_intervals':
        out = tx.sleep_intervals(frame, task)
    elif kind == 'paired_change':
        out = tx.paired_change(frame, task)
    elif kind == 'cfos_animal_means':
        out = tx.cfos_animal_means(frame)
    elif kind == 'identity_proportions':
        out = tx.identity_proportions(frame)
    elif kind == 'tracing_summary':
        out = tx.tracing_summary(frame, task['top_n'])
    elif kind == 'correlation':
        results, band = tx.correlation(frame)
        return {'association': results, 'fitted_mean_band': band}
    elif kind == 'human':
        from .human import analyze
        return analyze(frame, task)
    else:
        raise ValueError(f'Unsupported task kind: {kind}')
    if 'endpoint' in task:
        out['endpoint'] = task['endpoint']
    results = {'values': out}
    if task.get('summary_by'):
        results['summary'] = tx.summary(out, task['summary_by'])
    results['comparisons'] = run_comparisons(out, task['comparisons'])
    return results


def run(config_path, figure):
    config_path = Path(config_path).resolve()
    cfg = json.loads(config_path.read_text(encoding='utf-8'))
    if cfg['figure'] != figure:
        raise ValueError('Configuration belongs to another figure')
    # Input and output paths are relative to the repository root supplied by CLI cwd.
    out = Path(cfg['output']).resolve()
    if out.exists():
        raise FileExistsError('Choose a new output directory; existing results are preserved')
    names = [t['id'] for t in cfg['tasks']]
    if len(names) != len(set(names)) or any(not n.replace('_', '').isalnum() for n in names):
        raise ValueError('Task IDs must be unique alphanumeric names with optional underscores')
    computed, inputs = {}, {}
    for task in cfg['tasks']:
        if 'from_task' in task:
            frame = computed[task['from_task']]['values'].copy()
        else:
            path = Path(task['input']).resolve()
            # Only an explicitly declared input file is read; never scan data folders.
            frame = pd.read_csv(path, dtype={k: str for k in task['string_columns']})
            inputs[str(path)] = sha(path)
        allowed = set(task['columns'])
        if set(frame) != allowed:
            raise ValueError(f'{task["id"]}: provide exactly the documented final-table columns')
        tx.require_columns(frame, task['string_columns'])
        computed[task['id']] = execute(task, frame)
    # Finish validation and all calculations before creating any result directory.
    out.mkdir(parents=True, exist_ok=False)
    for name, tables in computed.items():
        for label, table in tables.items():
            table.to_csv(out/f'{name}_{label}.csv', index=False)
    (out/'executed_job.json').write_text(json.dumps(cfg, indent=2)+'\n', encoding='utf-8')
    modules = {p.name: sha(p) for p in Path(__file__).parent.glob('*.py')}
    provenance = dict(figure=figure, input_sha256=inputs, config_sha256=sha(config_path),
        module_sha256=modules, python=platform.python_version(), numpy=np.__version__,
        pandas=pd.__version__, scipy=scipy.__version__,
        methods='METHODS.md and explicit comparison families in executed_job.json',
        interpretation='Numerical adapter run; comparison with preserved manuscript results is required before claiming exact reproduction.')
    (out/'provenance.json').write_text(json.dumps(provenance, indent=2)+'\n', encoding='utf-8')
    print(out)
    return computed


def main(figure):
    parser = argparse.ArgumentParser(description=f'{figure}: final-analysis tables to numerical results')
    parser.add_argument('--config', required=True, type=Path)
    args = parser.parse_args()
    run(args.config, figure)
