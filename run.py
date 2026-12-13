from pathlib import Path
import sqlite3
import pandas as pd
ROOT=Path(__file__).resolve().parent
def run():
    results={}
    out=ROOT/'outputs'
    out.mkdir(exist_ok=True)
    with sqlite3.connect(':memory:') as db:
        for path in sorted((ROOT/'data').glob('*.csv')):
            source=pd.read_csv(path)
            source.to_sql('source',db,if_exists='replace',index=False)
            result=pd.read_sql_query((ROOT/'sql'/f'{path.stem}.sql').read_text(),db)
            result.to_csv(out/path.name,index=False)
            results[path.stem]=result
    return results
if __name__=='__main__':
    run()
