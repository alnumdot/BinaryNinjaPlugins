from binaryninja import *

def find_data_ptrs(bv: BinaryView):
    print("[*] Starting data pointer scan...")
    ptr_size = bv.address_size
    
    for seg in bv.segments:
        if seg.executable or not seg.writable:
            continue
        
        addr = seg.start
        while addr + ptr_size <= seg.end:
            val = bv.read_pointer(addr)
            if val and bv.get_function_at(val):
                sym = bv.get_symbol_at(addr)
                func = bv.get_function_at(val)
                name = sym.name if sym else ""
                func_name = func.name if func else ""
                print(f"{hex(addr)} {name} -> {hex(val)} {func_name}")
            addr += ptr_size
    
    print("[*] Done")

PluginCommand.register("Find Writable Function Ptrs", "List all referenced data function pointers", find_data_ptrs)