
// Mega Man 8 Function Exporter
// @category MegaMan8

import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.mem.MemoryBlock;
import java.io.*;
import java.nio.charset.StandardCharsets;

public class ExportMM8 extends GhidraScript {

    private PrintWriter writer(File file) throws IOException {
        return new PrintWriter(file, StandardCharsets.UTF_8.name());
    }

    private String csv(String value) {
        return "\"" + value.replace("\"", "\"\"") + "\"";
    }

    @Override
    public void run() throws Exception {

        String exportRoot = System.getenv("MM8_EXPORT_ROOT");
        File root = exportRoot != null
            ? new File(exportRoot)
            : new File(System.getProperty("user.dir"), "exports");

        File cDir = new File(root, "c");
        File asmDir = new File(root, "asm");

        cDir.mkdirs();
        asmDir.mkdirs();

        DecompInterface decomp = new DecompInterface();
        decomp.openProgram(currentProgram);

        FunctionManager fm = currentProgram.getFunctionManager();
        Listing listing = currentProgram.getListing();

        int count = 0;
        int failed = 0;

        try (PrintWriter inventory = writer(
                new File(root, "functions.csv"))) {

            inventory.println(
                "address,name,size,memory_block,status"
            );

            FunctionIterator functions = fm.getFunctions(true);

            while (functions.hasNext()) {

                monitor.checkCancelled();

                Function func = functions.next();

                String addr = func.getEntryPoint().toString();
                String name = func.getName();
                long size = func.getBody().getNumAddresses();

                String filename = addr.replace(':', '_');

                MemoryBlock block = currentProgram
                    .getMemory().getBlock(func.getEntryPoint());

                String blockName =
                    block != null ? block.getName() : "";

                String status = "success";

                try {
                    DecompileResults result =
                        decomp.decompileFunction(func, 60, monitor);

                    if (result.decompileCompleted()
                        && result.getDecompiledFunction() != null) {

                        try (PrintWriter out = writer(
                            new File(cDir, filename + ".c"))) {

                            out.print(
                                result.getDecompiledFunction().getC()
                            );
                        }

                    } else {
                        failed++;
                        status = "failed";
                    }

                } catch (Exception e) {
                    monitor.checkCancelled();
                    failed++;
                    status = "failed";
                    println(addr + ": " + e.getMessage());
                }

                try (PrintWriter out = writer(
                    new File(asmDir, filename + ".asm"))) {

                    InstructionIterator instructions =
                        listing.getInstructions(func.getBody(), true);

                    while (instructions.hasNext()) {
                        Instruction ins = instructions.next();

                        out.println(
                            ins.getAddress() + "  " + ins
                        );
                    }
                }

                inventory.println(
                    csv(addr) + "," +
                    csv(name) + "," +
                    size + "," +
                    csv(blockName) + "," +
                    csv(status)
                );

                count++;

                if (count % 100 == 0) {
                    println("Exported " + count + " functions");
                    inventory.flush();
                }
            }

        } finally {
            decomp.dispose();
        }

        println("========================");
        println("MM8 EXPORT COMPLETE");
        println("Total functions: " + count);
        println("Decompilation failures: " + failed);
        println("Output: " + root.getAbsolutePath());
    }
}
