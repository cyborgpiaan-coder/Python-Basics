import builtins
import inspect
all_items = dir(builtins)
builtin_functions=[name for name in all_items
if inspect.isbuiltin(getattr(builtins,name,None))
or inspect.isfunction(getattr(builtins,name,None))]
print("Buit-in Functions in Python: ")
print(sorted(builtin_functions))
print(f"/nTotal: {len(builtin_functions)}functions")