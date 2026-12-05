code = "x=5\ny = 10\nprint(x+y)"
res = compile(code, '<string>', 'exec')
exec(res)