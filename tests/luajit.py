"""Optional. Use the lupa Python package to test LuaJIT buffer handling."""
from lupa import luajit20, luajit21

for module in (luajit20, luajit21):
    lua = module.LuaRuntime()
    print(lua.eval("jit.version"), flush=True)
    lua.execute("dofile('tests/test.lua.txt'); io.stdout:flush()")
