#!/usr/bin/env python3
"""Transactional, single-host job/budget bookkeeping. Never calls a provider."""
import argparse
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation
import json
import re
import sqlite3


def money(value):
    try: d=Decimal(str(value))
    except InvalidOperation: raise ValueError('Invalid money')
    if not d.is_finite() or d<0 or d>Decimal('100000000'):
        raise ValueError('Money must be finite, nonnegative, <=100000000')
    return int((d*1000000).to_integral_value())

class Ledger:
    def __init__(self,path,budget):
        limit=money(budget)
        self.db=sqlite3.connect(str(path),timeout=10,isolation_level=None)
        self.db.row_factory=sqlite3.Row
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.execute('PRAGMA synchronous=FULL')
        self.db.execute('CREATE TABLE IF NOT EXISTS config (id INTEGER PRIMARY KEY CHECK(id=1), budget INTEGER NOT NULL)')
        self.db.execute('''CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, estimate INTEGER NOT NULL,
            state TEXT NOT NULL, remote_id TEXT, actual INTEGER, billing_evidence TEXT)''')
        self.db.execute('''CREATE TABLE IF NOT EXISTS events (
            seq INTEGER PRIMARY KEY, id TEXT NOT NULL, state TEXT NOT NULL,
            at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), detail TEXT NOT NULL)''')
        with self.transaction():
            self.db.execute('INSERT OR IGNORE INTO config VALUES(1,?)',(limit,))
            if self.db.execute('SELECT budget FROM config').fetchone()[0]!=limit:
                raise ValueError('Budget differs from existing ledger; explicit authorized migration required')
    @contextmanager
    def transaction(self):
        self.db.execute('BEGIN IMMEDIATE')
        try: yield
        except BaseException:
            self.db.execute('ROLLBACK');raise
        else: self.db.execute('COMMIT')
    def close(self): self.db.close()
    def snapshot(self):
        with self.transaction(): return self._snapshot()
    def _snapshot(self):
        total=self.db.execute('SELECT budget FROM config').fetchone()[0]
        spent=self.db.execute('SELECT COALESCE(SUM(actual),0) FROM jobs WHERE state IN (\'completed\',\'failed\')').fetchone()[0]
        reserved=self.db.execute('SELECT COALESCE(SUM(estimate),0) FROM jobs WHERE state IN (\'reserved\',\'submitting\',\'submitted\',\'unknown\')').fetchone()[0]
        return {'budget_usd':total/1e6,'spent_usd':spent/1e6,'reserved_usd':reserved/1e6,
                'remaining_usd':(total-spent-reserved)/1e6,'over_budget':spent+reserved>total,
                'jobs':[dict(r) for r in self.db.execute('SELECT id,fingerprint,state,remote_id FROM jobs ORDER BY id')]}
    def record(self,id,state):
        self.db.execute('INSERT INTO events(id,state,detail) VALUES(?,?,?)',(id,state,json.dumps(self.get(id),sort_keys=True)))
    def reserve(self,id,fingerprint,estimate):
        if not re.fullmatch(r'[a-zA-Z0-9_.-]{1,100}',id): raise ValueError('Unsafe operation ID')
        if not re.fullmatch(r'[a-f0-9]{64}',fingerprint): raise ValueError('Expected safe SHA-256 fingerprint')
        amount=money(estimate)
        with self.transaction():
            existing=self.db.execute('SELECT * FROM jobs WHERE id=?',(id,)).fetchone()
            if existing:
                if existing['fingerprint']!=fingerprint or existing['estimate']!=amount:
                    raise ValueError('Operation ID reused for different inputs or estimate')
                return dict(existing)
            total=self.db.execute('SELECT budget FROM config').fetchone()[0]
            commitments=self.db.execute("SELECT COALESCE(SUM(CASE WHEN state IN ('completed','failed') THEN actual WHEN state='cancelled' THEN 0 ELSE estimate END),0) FROM jobs").fetchone()[0]
            if amount>total-commitments: raise ValueError('Reservation exceeds remaining budget')
            self.db.execute('INSERT INTO jobs VALUES(?,?,?,\'reserved\',NULL,NULL,NULL)',(id,fingerprint,amount));self.record(id,'reserved')
        return self.get(id)
    def get(self,id):
        r=self.db.execute('SELECT * FROM jobs WHERE id=?',(id,)).fetchone()
        if not r: raise ValueError('Unknown operation')
        return dict(r)
    def transition(self,id,action,value=None,actual=None,evidence=None):
        with self.transaction():
            r=self.get(id);old=r['state'];remote=r['remote_id'];bill=r['actual'];billing_evidence=r['billing_evidence']
            if action=='intent':
                if old!='reserved': raise ValueError('Intent requires reserved state')
                new='submitting'
            elif action=='submitted':
                if old not in ('submitting','unknown','submitted'): raise ValueError('Submission requires intent/recovery')
                if not value or len(value)>500: raise ValueError('Remote job ID required')
                if remote and remote!=value: raise ValueError('Remote ID cannot change')
                remote=value;new='submitted'
            elif action=='unknown':
                if old not in ('submitting','submitted','unknown'): raise ValueError('Unknown requires possibly submitted job')
                new='unknown'
            elif action=='cancel':
                if old!='reserved': raise ValueError('Only never-submitted reservations can cancel')
                new='cancelled'
            elif action=='finish':
                if value not in ('completed','failed'): raise ValueError('Invalid final state')
                amount=money(actual)
                if not isinstance(evidence,str) or not evidence.strip(): raise ValueError('Known billing evidence required; keep unknown reserved otherwise')
                billing_evidence=evidence.strip()
                if old in ('completed','failed'):
                    if old==value and bill==amount: return r
                    raise ValueError('Terminal job is immutable')
                if old not in ('submitting','submitted','unknown'): raise ValueError('Finish requires submission evidence')
                bill=amount;new=value
            else: raise ValueError('Unknown action')
            self.db.execute('UPDATE jobs SET state=?,remote_id=?,actual=?,billing_evidence=? WHERE id=?',(new,remote,bill,billing_evidence,id));self.record(id,new)
        return self.get(id)

def main():
    p=argparse.ArgumentParser();p.add_argument('--db',required=True);p.add_argument('--budget',required=True)
    sub=p.add_subparsers(dest='command',required=True)
    q=sub.add_parser('reserve');q.add_argument('id');q.add_argument('fingerprint');q.add_argument('estimate')
    for name in ('intent','unknown','cancel'):
        q=sub.add_parser(name);q.add_argument('id')
    q=sub.add_parser('submitted');q.add_argument('id');q.add_argument('remote_id')
    q=sub.add_parser('finish');q.add_argument('id');q.add_argument('state',choices=['completed','failed']);q.add_argument('actual');q.add_argument('--evidence',required=True)
    sub.add_parser('snapshot');a=p.parse_args();l=None
    try:
        l=Ledger(a.db,a.budget)
        if a.command=='reserve': result=l.reserve(a.id,a.fingerprint,a.estimate)
        elif a.command=='snapshot': result=l.snapshot()
        else: result=l.transition(a.id,a.command,getattr(a,'remote_id',getattr(a,'state',None)),getattr(a,'actual',None),getattr(a,'evidence',None))
        print(json.dumps(result,indent=2))
    except (ValueError,sqlite3.Error) as e:
        print(json.dumps({'error':str(e)}));return 2
    finally:
        if l: l.close()
    return 0
if __name__=='__main__': raise SystemExit(main())
