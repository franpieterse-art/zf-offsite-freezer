import os, secrets, hmac, json
from flask import Flask, request, jsonify, send_from_directory
import psycopg
app=Flask(__name__,static_folder='public',static_url_path='')
app.config['MAX_CONTENT_LENGTH']=20*1024*1024

def db():
    return psycopg.connect(os.environ['DATABASE_URL'])

def init():
    with db() as c:
        c.execute('CREATE TABLE IF NOT EXISTS freezer_stock (id integer PRIMARY KEY, payload jsonb NOT NULL)')
@app.get('/')
def home(): return send_from_directory('public','index.html')
@app.after_request
def no_cache(r):
    if request.path.startswith('/api/') or request.path=='/': r.headers['Cache-Control']='no-store'
    return r
@app.get('/api/stock')
def stock():
    with db() as c:
        row=c.execute('SELECT payload FROM freezer_stock WHERE id=1').fetchone()
    return jsonify(row[0] if row else {'data':[],'label':'No shared inventory imported yet'})
@app.post('/api/stock')
def upload():
    password=os.environ.get('ADMIN_PASSWORD','')
    if not password or not hmac.compare_digest(request.headers.get('X-Admin-Password','').encode(),password.encode()): return jsonify(error='Incorrect administrator password'),403
    p=request.get_json(silent=True)
    import math
    if not isinstance(p,dict) or not isinstance(p.get('label'),str) or not isinstance(p.get('data'),list) or not p['data'] or len(p['data'])>100000: return jsonify(error='Invalid inventory'),400
    for r in p['data']:
        if not isinstance(r,list) or len(r)!=4 or not isinstance(r[0],str) or not r[0].startswith('F1-') or not isinstance(r[1],str) or not r[1] or type(r[2]) not in (int,float) or not math.isfinite(r[2]) or not isinstance(r[3],str): return jsonify(error='Invalid stock row'),400
    with db() as c:
        c.execute('INSERT INTO freezer_stock VALUES (1,%s::jsonb) ON CONFLICT (id) DO UPDATE SET payload=EXCLUDED.payload',(json.dumps(p),))
    return jsonify(ok=True)
init()
