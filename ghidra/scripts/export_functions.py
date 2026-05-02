## export_functions.py
## Ghidra Script — Export all functions to JSON
## Run via: Script Manager > export_functions.py
##
## Output: /tmp/ghidra_functions.json

# @author NuRichter
# @category Analysis
# @keybinding
# @menupath
# @toolbar

import json

def run():
    functions = []
    func_mgr = currentProgram.getFunctionManager()

    for func in func_mgr.getFunctions(True):
        entry = func.getEntryPoint().getOffset()
        name  = func.getName()
        size  = func.getBody().getNumAddresses()
        ns    = func.getParentNamespace().getName()

        functions.append({
            "name":       name,
            "address":    hex(entry),
            "size_bytes": size,
            "namespace":  ns,
            "is_thunk":   func.isThunk(),
            "is_external": func.isExternal(),
        })

    output_path = "/tmp/ghidra_functions.json"
    with open(output_path, "w") as f:
        json.dump(functions, f, indent=2)

    print(f"[+] Exported {len(functions)} functions to {output_path}")

run()
