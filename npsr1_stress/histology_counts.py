"""Persistent blinded count ledger: one current row per image sample."""
import csv
import os
import tempfile
from pathlib import Path

LEGACY_FIELDS = ['sample_name', 'roi_count', 'completed_roi_count', 'count_status',
          'vglut2_positive_total', 'vglut2_cfos_double_positive', 'vglut2_positive_only',
          'roi_area_mm2', 'updated_at_utc', 'annotation_file']
FIELDS = ['sample_name', 'animal_blind_id', 'acquisition_number'] + LEGACY_FIELDS[1:]


def summarize(data, annotation_file):
    rois = data['rois']
    marks = [m for r in rois for m in r.get('phenotype_marks', [])]
    complete = sum(bool(r.get('phenotype_scored')) for r in rois)
    started = bool(marks) or any(r.get('phenotype_started') or r.get('phenotype_scored') for r in rois)
    both = sum(m['kind'] == 'double' for m in marks)
    status = 'complete' if rois and complete == len(rois) else 'in_progress' if started else 'not_scored'
    return dict(zip(FIELDS, [data['blind_id'], data.get('animal_blind_id',''), data.get('acquisition_number',''), len(rois), complete, status,
                            len(marks) if started else '', both if started else '',
                            len(marks)-both if started else '',
                            sum(r['area_mm2'] for r in rois), data['saved_at'], annotation_file]))


def upsert(path, row, metadata=None):
    """Replace the selected sample row, retain all other samples, write atomically."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = {}
    if path.exists():
        with path.open(newline='', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            if reader.fieldnames not in [FIELDS, LEGACY_FIELDS]:
                raise ValueError('Existing count CSV has a different schema; it was not overwritten.')
            rows = {r['sample_name']: r for r in reader}
        if reader.fieldnames == LEGACY_FIELDS:
            import shutil
            backup=path.with_name(path.stem+'_before_animal_columns.csv')
            if not backup.exists():shutil.copy2(path,backup)
    for r in rows.values():
        m=(metadata or {}).get(r['sample_name'],{})
        for key in ['animal_blind_id','acquisition_number']:
            r[key]=m.get(key,r.get(key,''))
    rows[row['sample_name']] = row
    fd, name = tempfile.mkstemp(prefix='counts_', suffix='.tmp', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows[k] for k in sorted(rows))
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)
    return len(rows)
