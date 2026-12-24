#!/usr/bin/env python3
"""Validate the public ioBroker TSV profiles without external dependencies."""
import csv,json,math,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HEADER=['_address','name','description','unit','type','len','factor','offset','formula','role','room','poll','wp','cw','isScale']
LENGTHS={'uint16be':1,'int16be':1,'uint32be':2,'int32be':2,'floatbe':2}
PRIVATE_IP=re.compile(r'(?<![\w.])(?:192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})(?![\w.])')
def require(ok,message):
 if not ok:raise ValueError(message)
def validate():
 catalog=json.loads((ROOT/'katalog.json').read_text(encoding='utf-8'));total=0;files=0
 for entry in catalog['devices']:
  directory=ROOT/entry['directory'];meta=json.loads((directory/'geraet.json').read_text(encoding='utf-8'))
  require((directory/'README.md').exists(),f'{directory}: README fehlt')
  require(meta['addressing']=='zero-based-protocol-address; ioBroker showAliases=false',f'{directory}: Adresskonvention')
  require(len(entry['profiles'])==len(meta['profiles']),f'{directory}: Katalog unvollständig')
  for profile in meta['profiles']:
   path=directory/profile['file'];fc=profile['function_code'];require(fc in [1,2,3,4],f'{path}: Schreibfunktion')
   with path.open(encoding='utf-8',newline='') as f:
    reader=csv.DictReader(f,delimiter='\t');require(reader.fieldnames==HEADER,f'{path}: falsche TSV-Kopfzeile');rows=list(reader)
   require(len(rows)==len(profile['registers']),f'{path}: JSON/TSV-Zeilenanzahl')
   catalog_entry=next(p for p in entry['profiles'] if p['file']==profile['file']);require(catalog_entry['register_count']==len(rows),f'{path}: Katalog-Zeilenanzahl')
   names=set();addresses=set()
   for row,reg in zip(rows,profile['registers']):
    require(None not in row and all(v is not None for v in row.values()),f'{path}: Spaltenfehler')
    a=int(row['_address']);n=int(row['len']);t=row['type'];factor=float(row['factor']);offset=float(row['offset'])
    require(0<=a<=65535 and a+n<=65536,f'{path}: Adresse außerhalb Bereich')
    require(t in LENGTHS and n==LENGTHS[t],f'{path}: Breite/Typ unvereinbar bei {a}: {t}/{n}')
    require(math.isfinite(factor) and factor!=0 and math.isfinite(offset),f'{path}: ungültiger Faktor')
    require(a not in addresses and row['name'] not in names,f'{path}: doppelte Adresse oder Name: {a}')
    addresses.add(a);names.add(row['name'])
    require(re.fullmatch(r'[A-Za-z0-9_]+',row['name']) is not None,f'{path}: nicht portabler Name')
    require(row['wp']=='false' and row['cw']=='false' and row['isScale']=='false',f'{path}: Schreib-/Skalierfreigabe')
    require(row['poll'] in ['true','false'],f'{path}: Pollwert')
    require(row['room']=='',f'{path}: installationsspezifischer Raum')
    require(a==reg['address'] and n==reg['length'] and t==reg['data_type'] and factor==reg['factor'] and row['name']==reg['name'] and row['description']==reg['description'] and row['unit']==reg['unit'] and row['formula']==reg['formula'] and (row['poll']=='true')==reg['poll'],f'{path}: JSON/TSV-Abweichung bei {a}')
    require(reg['writable'] is False,f'{path}: JSON-Schreibfreigabe')
   files+=1;total+=len(rows)
 for path in ROOT.rglob('*'):
  if '.git' in path.parts or not path.is_file() or path.suffix not in ['.md','.tsv','.json','.yml']:continue
  text=path.read_text(encoding='utf-8');require(PRIVATE_IP.search(text) is None,f'{path}: private IP-Adresse')
  require(re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]+|-----BEGIN .*PRIVATE KEY-----',text) is None,f'{path}: Geheimnis-Muster')
 print(f'OK: {len(catalog["devices"])} Geräte, {files} TSV-Dateien, {total} Importzeilen; JSON konsistent, Schreibzugriffe aus.')
if __name__=='__main__':
 try:validate()
 except Exception as exc:print(f'FEHLER: {exc}',file=sys.stderr);sys.exit(1)
