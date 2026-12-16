
# Export Mega Man 8 functions
# @category MegaMan8

import os
import csv
from ghidra.app.decompiler import DecompInterface

root = os.environ.get("MM8_EXPORT_ROOT", os.path.join(os.getcwd(), "exports"))

for folder in ["c", "asm"]:
    path = os.path.join(root, folder)
    if not os.path.exists(path):
        os.makedirs(path)

decomp = DecompInterface()
decomp.openProgram(currentProgram)

fm = currentProgram.getFunctionManager()
listing = currentProgram.getListing()

count = 0
failed = 0

with open(os.path.join(root, "functions.csv"), "wb") as f:
    writer = csv.writer(f)
    writer.writerow([
        "address", "name", "size",
        "memory_block", "status"
    ])

    for func in fm.getFunctions(True):
        monitor.checkCancelled()

        addr = func.getEntryPoint()
        name = func.getName()
        size = func.getBody().getNumAddresses()
        block = currentProgram.getMemory().getBlock(addr)
        block_name = block.getName() if block else ""

        filename = str(addr).replace(":", "_")
        status = "success"

        result = decomp.decompileFunction(func, 60, monitor)

        if result.decompileCompleted():
            code = result.getDecompiledFunction().getC()

            with open(os.path.join(root, "c", filename + ".c"), "w") as out:
                out.write(code)
        else:
            failed += 1
            status = "failed"

        with open(os.path.join(root, "asm", filename + ".asm"), "w") as out:
            instructions = listing.getInstructions(func.getBody(), True)

            for ins in instructions:
                out.write("%s  %s\n" % (
                    ins.getAddress(), ins
                ))

        writer.writerow([
            str(addr), name, size,
            block_name, status
        ])

        count += 1

        if count % 100 == 0:
            print("Exported %d functions" % count)

decomp.dispose()

print("Export complete")
print("Total functions: %d" % count)
print("Decompilation failures: %d" % failed)
