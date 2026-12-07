"""Public synthetic-data rail visibility demo; no network calls."""
from __future__ import annotations
import argparse
import csv
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {'AVAILABLE', 'IN_TRANSIT', 'PICKED_UP'}
RELEASES = {'RELEASED', 'HELD'}


def read_csv(path):
    with Path(path).open(newline='', encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))


def date_value(value):
    try:
        return date.fromisoformat(value) if value else None
    except (TypeError, ValueError):
        return None


def timestamp_value(value):
    try:
        return datetime.fromisoformat(value) if value else None
    except (TypeError, ValueError):
        return None


def index_sources(bnsf, up):
    index = {}
    for railroad, rows in [('BNSF', bnsf), ('UP', up)]:
        for raw in rows:
            key = (raw['container'].strip().upper(), railroad)
            index.setdefault(key, []).append({
                'status': raw.get('status', raw.get('current_status', '')),
                'rail_lfd': raw.get('storage_lfd', ''),
                'first_chargeable_day': raw.get('first_chargeable_day', ''),
                'pickup_number': raw.get('pickup_number', ''),
                'release_status': raw.get('release_status', ''),
                'last_event_date': raw.get('last_event_date', ''),
                'source_timestamp': raw.get('source_timestamp', ''),
            })
    return index


def evaluate(record, matches, as_of):
    flags, actions, updates = [], [], []
    rank = 0
    labels = ['LOW', 'REVIEW', 'MEDIUM', 'HIGH']
    def flag(level, name, action, update=False):
        nonlocal rank
        rank = max(rank, level)
        flags.append(name)
        actions.append(action)
        if update:
            updates.append(name)

    source = matches[0] if len(matches) == 1 else {}
    if not matches:
        flag(1, 'MISSING_SOURCE', 'Retrieve railroad status', True)
    elif len(matches) > 1:
        flag(1, 'DUPLICATE_SOURCE', 'Resolve duplicate source records before relying on status', True)

    status = source.get('status', '')
    if source:
        ts = timestamp_value(source.get('source_timestamp'))
        if ts is None or not 0 <= (as_of - ts.date()).days <= 1:
            flag(1, 'STALE_OR_INVALID_SOURCE', 'Refresh or verify source timestamp', True)
        if status not in STATUSES:
            flag(1, 'UNKNOWN_STATUS', 'Review source status', True)
        if source.get('release_status') not in RELEASES:
            flag(2, 'UNKNOWN_RELEASE', 'Verify release information', True)

    dates = {}
    for field, value in [('internal_lfd', record.get('lfd', '')),
                         ('rail_lfd', source.get('rail_lfd', '')),
                         ('first_chargeable_day', source.get('first_chargeable_day', '')),
                         ('pickup_date', record.get('pickup_date', ''))]:
        parsed = date_value(value)
        dates[field] = parsed
        if value and parsed is None:
            flag(1, 'INVALID_' + field.upper(), 'Verify ' + field, True)
    if dates['internal_lfd'] and dates['rail_lfd'] and dates['internal_lfd'] != dates['rail_lfd']:
        flag(1, 'LFD_CONFLICT', 'Reconcile internal and railroad LFD', True)
    if dates['rail_lfd'] and not dates['internal_lfd']:
        flag(1, 'INTERNAL_LFD_MISSING', 'Review railroad LFD for internal update', True)

    pickup = dates['pickup_date']
    if pickup and pickup > as_of:
        flag(1, 'FUTURE_PICKUP_DATE', 'Verify recorded pickup date', True)
        pickup = None
    if pickup and status == 'PICKED_UP' and not flags:
        priority = 'DONE'
    else:
        if pickup and status != 'PICKED_UP':
            flag(2, 'PICKUP_CONFLICT', 'Verify pickup against railroad status', True)
        if not pickup and status == 'PICKED_UP':
            flag(2, 'PICKUP_UPDATE_NEEDED', 'Verify pickup and update internal record', True)
        if status != 'PICKED_UP':
            candidates = [(k, dates[k]) for k in ['internal_lfd','rail_lfd','first_chargeable_day'] if dates[k]]
            for name, day in candidates:
                delta = (day-as_of).days
                # LFD and first chargeable day are distinct; each is a review trigger only.
                if delta <= 0:
                    flag(3, name.upper()+'_TODAY_OR_PAST', 'Urgently review '+name.replace('_',' '))
                elif delta == 1:
                    flag(2, name.upper()+'_TOMORROW', 'Review '+name.replace('_',' '))
            if status == 'AVAILABLE':
                if not candidates:
                    flag(2, 'NO_CHARGE_DATE', 'Verify applicable charge deadline', True)
                if record['railroad'] == 'BNSF' and not source.get('pickup_number'):
                    flag(3, 'MISSING_PICKUP_NUMBER', 'Verify BNSF pickup information', True)
            if source.get('release_status') == 'HELD':
                flag(2, 'RELEASE_HELD', 'Resolve release hold')
        priority = labels[rank]
    return {**record, **source, 'as_of': as_of.isoformat(), 'priority': priority,
            'flags': '; '.join(flags), 'suggested_action': '; '.join(dict.fromkeys(actions)) or ('No action' if priority == 'DONE' else 'Monitor'),
            'update_need': '; '.join(updates)}


def build_views(internal, bnsf, up, as_of):
    index = index_sources(bnsf, up)
    results, seen = [], set()
    for raw in internal:
        record = {**raw, 'container': raw['container'].strip().upper(), 'railroad': raw['railroad'].strip().upper()}
        key = (record['container'], record['railroad'])
        if key in seen:
            raise ValueError(f'Duplicate internal key: {key}; reconcile before processing')
        seen.add(key)
        results.append(evaluate(record, index.get(key, []), as_of))
    for key in sorted(set(index) - seen):
        results.append(evaluate({'container': key[0], 'railroad': key[1]}, index[key], as_of) | {
            'priority': 'REVIEW', 'flags': 'UNMATCHED_SOURCE', 'suggested_action': 'Verify whether this container belongs in the internal tracking scope', 'update_need': 'UNMATCHED_SOURCE'})
    order = {'HIGH': 0, 'MEDIUM': 1, 'REVIEW': 2, 'LOW': 3, 'DONE': 4}
    results.sort(key=lambda r: (order[r['priority']], r['container'], r['railroad']))
    return results, [r for r in results if r['update_need']]


FIELDS = ['container','railroad','priority','suggested_action','flags','bl','ref','trucker','eta','lfd','pickup_date',
          'status','rail_lfd','pickup_number','first_chargeable_day','release_status','last_event_date','source_timestamp','as_of','update_need']


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--as-of', type=date.fromisoformat, default=date(2026,10,19))
    parser.add_argument('--data-dir', type=Path, default=ROOT/'data')
    parser.add_argument('--output-dir', type=Path, default=ROOT/'output')
    args = parser.parse_args()
    actions, updates = build_views(*(read_csv(args.data_dir/name) for name in ['trucking_summary.csv','bnsf_sample.csv','up_sample.csv']), args.as_of)
    write_csv(args.output_dir/'rail_action_view.csv', actions)
    write_csv(args.output_dir/'update_need.csv', updates)
    print(f'Generated {len(actions)} action records; {len(updates)} records require verification/update.')
    for priority in ['HIGH','MEDIUM','REVIEW','LOW','DONE']:
        print(f'{priority}: {sum(r["priority"] == priority for r in actions)}')


if __name__ == '__main__':
    main()
