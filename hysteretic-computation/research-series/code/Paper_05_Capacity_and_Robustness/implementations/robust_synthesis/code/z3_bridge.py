



import ctypes,ctypes.util,json,os,importlib.util
from pathlib import Path

def solve(smt: str, timeout_ms=10000):
    choices=[os.environ.get('Z3_LIBRARY'),ctypes.util.find_library('z3')]
    spec=importlib.util.find_spec('z3')
    if spec and spec.submodule_search_locations:
        folder=Path(next(iter(spec.submodule_search_locations)))/'lib'
        choices += [str(folder/name) for name in ['libz3.so','libz3.dylib','libz3.dll']]
    choices += ['libz3.so.4','libz3.dylib','libz3.dll']
    z=None
    for candidate in choices:
        if not candidate:continue
        try:z=ctypes.CDLL(candidate);break
        except OSError:pass
    if z is None:
        raise RuntimeError('Z3 shared library not found. Install z3-solver or set Z3_LIBRARY to its shared-library path. Core certificate checks do not require Z3.')
    ptr=ctypes.c_void_p
    def bind(name,argtypes,restype):
        f=getattr(z,name);f.argtypes=argtypes;f.restype=restype;return f
    mkc=bind('Z3_mk_config',[],ptr);sp=bind('Z3_set_param_value',[ptr,ctypes.c_char_p,ctypes.c_char_p],None)
    mkctx=bind('Z3_mk_context',[ptr],ptr);dc=bind('Z3_del_config',[ptr],None);dctx=bind('Z3_del_context',[ptr],None)
    mks=bind('Z3_mk_solver',[ptr],ptr);inc=bind('Z3_solver_inc_ref',[ptr,ptr],None);dec=bind('Z3_solver_dec_ref',[ptr,ptr],None)
    fs=bind('Z3_solver_from_string',[ptr,ptr,ctypes.c_char_p],None);check=bind('Z3_solver_check',[ptr,ptr],ctypes.c_int)
    gm=bind('Z3_solver_get_model',[ptr,ptr],ptr);mts=bind('Z3_model_to_string',[ptr,ptr],ctypes.c_char_p)
    reason=bind('Z3_solver_get_reason_unknown',[ptr,ptr],ctypes.c_char_p)
    cfg=mkc();sp(cfg,b'timeout',str(int(timeout_ms)).encode());ctx=mkctx(cfg);dc(cfg);sol=mks(ctx);inc(ctx,sol)
    try:
        fs(ctx,sol,smt.encode());r=check(ctx,sol)
        return {'status':{1:'sat',-1:'unsat',0:'unknown'}[r],
                'model':mts(ctx,gm(ctx,sol)).decode() if r==1 else None,
                'reason':reason(ctx,sol).decode() if r==0 else None}
    finally:dec(ctx,sol);dctx(ctx)

if __name__=='__main__':
    print(solve('(declare-const x Real) (assert (> x 2)) (assert (< x 3))'))
