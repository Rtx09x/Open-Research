from copy import deepcopy
import json
from phase import check,H

def main():
 d=json.loads((H/'graph.json').read_text());assert check(d)>0
 for kind in ('coefficient','dual'):
  v=deepcopy(d)
  if kind=='coefficient':v['blocks'][0][1]=1+v['blocks'][0][1]%3
  else:v['dual']=[0]*len(v['dual'])
  try:check(v)
  except AssertionError:continue
  raise ArithmeticError('Mutated certificate not rejected')
 print('Both deliberately altered inputs rejected.')
if __name__=='__main__':main()
