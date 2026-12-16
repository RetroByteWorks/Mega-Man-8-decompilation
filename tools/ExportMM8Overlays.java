// Mega Man 8 overlay exporter.
// @category MegaMan8
//
// Export paths are module-specific so that identical runtime addresses in
// different overlays never collide.  This is deliberately separate from the
// resident executable ExportMM8.java script.

import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import ghidra.program.model.listing.FunctionManager;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import ghidra.program.model.listing.Listing;
import ghidra.program.model.mem.MemoryBlock;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;

public class ExportMM8Overlays extends GhidraScript {

    private static String csv(String value) {
        if (value == null) {
            value = "";
        }
        return "\"" + value.replace("\"", "\"\"") + "\"";
    }

    private static String getArg(String[] args, String key) {
        for (int i = 0; i < args.length; i++) {
            String arg = args[i];
            if (arg.startsWith("--")) {
                arg = arg.substring(2);
            } else if (arg.startsWith("-")) {
                arg = arg.substring(1);
            }
            if (arg.equals(key) && i + 1 < args.length) {
                if (args[i + 1].equals("=") && i + 2 < args.length) {
                    return args[i + 2];
                }
                return args[i + 1];
            }
            if (arg.startsWith(key + "=")) {
                String value = arg.substring(key.length() + 1);
                if (value.length() == 0 && i + 1 < args.length) {
                    if (args[i + 1].equals("=") && i + 2 < args.length) {
                        return args[i + 2];
                    }
                    if (!args[i + 1].startsWith("-")) {
                        return args[i + 1];
                    }
                }
                return value;
            }
        }
        return null;
    }

    private static String safeFilePart(String value) {
        return value.replace(':', '_').replace('\\', '_').replace('/', '_');
    }

    private static PrintWriter writer(File file) throws Exception {
        File parent = file.getParentFile();
        if (parent != null) {
            parent.mkdirs();
        }
        return new PrintWriter(new OutputStreamWriter(
            new FileOutputStream(file), StandardCharsets.UTF_8));
    }

    @Override
    public void run() throws Exception {
        String outputRootName = getArg(getScriptArgs(), "outputRoot");
        String module = getArg(getScriptArgs(), "module");
        if (outputRootName == null) {
            throw new IllegalArgumentException("Required script argument: -outputRoot");
        }
        if (module == null || module.length() == 0) {
            module = currentProgram.getName();
        }
        if (module.toLowerCase().endsWith(".bin")) {
            module = module.substring(0, module.length() - 4);
        }

        File moduleRoot = new File(outputRootName, module);
        File cDir = new File(moduleRoot, "c");
        File asmDir = new File(moduleRoot, "asm");
        cDir.mkdirs();
        asmDir.mkdirs();

        DecompInterface decompiler = new DecompInterface();
        decompiler.openProgram(currentProgram);
        FunctionManager functionManager = currentProgram.getFunctionManager();
        Listing listing = currentProgram.getListing();

        int count = 0;
        int failed = 0;
        int cExports = 0;
        int asmExports = 0;
        int instructionCount = 0;

        PrintWriter inventory = writer(new File(moduleRoot, "functions.csv"));
        inventory.println("address,name,size_bytes,instruction_count,memory_block,status");
        try {
            FunctionIterator functions = functionManager.getFunctions(true);
            while (functions.hasNext()) {
                monitor.checkCancelled();
                Function function = functions.next();
                Address address = function.getEntryPoint();
                String addressText = address.toString();
                String fileName = safeFilePart(addressText);
                long size = function.getBody().getNumAddresses();
                MemoryBlock block = currentProgram.getMemory().getBlock(address);
                String blockName = block == null ? "" : block.getName();
                int functionInstructionCount = 0;

                PrintWriter asm = writer(new File(asmDir, fileName + ".asm"));
                try {
                    InstructionIterator instructions = listing.getInstructions(function.getBody(), true);
                    while (instructions.hasNext()) {
                        functionInstructionCount++;
                        instructionCount++;
                        Instruction instruction = instructions.next();
                        asm.println(instruction.getAddress() + "  " + instruction);
                    }
                } finally {
                    asm.close();
                }
                asmExports++;

                String status = "success";
                DecompileResults result = null;
                try {
                    result = decompiler.decompileFunction(function, 60, monitor);
                    if (result == null || !result.decompileCompleted() ||
                        result.getDecompiledFunction() == null) {
                        status = "failed";
                        failed++;
                    } else {
                        PrintWriter c = writer(new File(cDir, fileName + ".c"));
                        try {
                            c.print(result.getDecompiledFunction().getC());
                        } finally {
                            c.close();
                        }
                        cExports++;
                    }
                } catch (Exception e) {
                    status = "failed";
                    failed++;
                    println(addressText + ": " + e.getMessage());
                }

                inventory.println(csv(addressText) + "," + csv(function.getName()) + "," +
                    size + "," + functionInstructionCount + "," + csv(blockName) + "," +
                    csv(status));
                count++;
                if (count % 100 == 0) {
                    inventory.flush();
                    println(module + ": exported " + count + " functions");
                }
            }
        } finally {
            inventory.close();
            decompiler.dispose();
        }

        PrintWriter summary = writer(new File(moduleRoot, "export_summary.txt"));
        try {
            summary.println("module=" + module);
            summary.println("functions=" + count);
            summary.println("functions_csv_rows=" + count);
            summary.println("c_exports=" + cExports);
            summary.println("asm_exports=" + asmExports);
            summary.println("decompilation_failures=" + failed);
            summary.println("instructions=" + instructionCount);
            summary.println("load_base=0x801d8000");
            summary.println("c_directory=" + cDir.getAbsolutePath());
            summary.println("asm_directory=" + asmDir.getAbsolutePath());
            summary.println("export_integrity=" +
                (asmExports == count && cExports + failed == count ? "PASS" : "FAIL"));
        } finally {
            summary.close();
        }

        println("MM8 overlay export complete: " + module);
        println("Functions: " + count);
        println("C exports: " + cExports + ", ASM exports: " + asmExports);
        println("Decompilation failures: " + failed);
        if (asmExports != count || cExports + failed != count) {
            println("WARNING: export count integrity check failed");
        }
        println("Output: " + moduleRoot.getAbsolutePath());
    }
}
