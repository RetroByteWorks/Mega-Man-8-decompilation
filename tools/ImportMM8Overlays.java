// Mega Man 8 overlay importer and analysis seeder.
// @category MegaMan8
//
// This script is intended for a raw BinaryLoader import.  It does not open or
// modify the resident MM8 Ghidra project.  One invocation operates on one
// overlay program; the Windows batch workflow invokes it once per BIN file.

import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.data.DWordDataType;
import ghidra.program.model.listing.CommentType;
import ghidra.program.model.listing.Data;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionManager;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import ghidra.program.model.listing.Listing;
import ghidra.program.model.listing.Program;
import ghidra.program.model.mem.MemoryBlock;
import ghidra.program.model.symbol.Reference;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class ImportMM8Overlays extends GhidraScript {

    private static final long OVERLAY_BASE = 0x801d8000L;
    private static final long CALLBACK_ADDRESS = 0x801d9724L;

    private static class Row {
        Map<String, String> values = new LinkedHashMap<String, String>();
    }

    private static String value(Row row, String key) {
        String value = row.values.get(key);
        return value == null ? "" : value.trim();
    }

    private static String normalizeAddress(String text) {
        text = text.trim().toLowerCase();
        int colon = text.lastIndexOf(':');
        if (colon >= 0) {
            text = text.substring(colon + 1);
        }
        if (text.startsWith("0x")) {
            text = text.substring(2);
        }
        while (text.startsWith("0") && text.length() > 1) {
            text = text.substring(1);
        }
        return "0x" + text;
    }

    private static long parseNumber(String text) {
        text = text.trim().toLowerCase();
        if (text.startsWith("0x")) {
            return Long.parseLong(text.substring(2), 16);
        }
        return Long.parseLong(text);
    }

    private static List<String> splitCsv(String line) {
        List<String> result = new ArrayList<String>();
        StringBuilder field = new StringBuilder();
        boolean quoted = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (c == '"') {
                if (quoted && i + 1 < line.length() && line.charAt(i + 1) == '"') {
                    field.append('"');
                    i++;
                } else {
                    quoted = !quoted;
                }
            } else if (c == ',' && !quoted) {
                result.add(field.toString());
                field.setLength(0);
            } else {
                field.append(c);
            }
        }
        result.add(field.toString());
        return result;
    }

    private static List<Row> readCsv(File file) throws Exception {
        List<Row> rows = new ArrayList<Row>();
        if (file == null || !file.isFile()) {
            return rows;
        }
        BufferedReader reader = new BufferedReader(new InputStreamReader(
            new FileInputStream(file), StandardCharsets.UTF_8));
        try {
            String headerLine = reader.readLine();
            if (headerLine == null) {
                return rows;
            }
            List<String> headers = splitCsv(headerLine);
            String line;
            while ((line = reader.readLine()) != null) {
                if (line.trim().length() == 0) {
                    continue;
                }
                List<String> fields = splitCsv(line);
                Row row = new Row();
                for (int i = 0; i < headers.size(); i++) {
                    row.values.put(headers.get(i), i < fields.size() ? fields.get(i) : "");
                }
                rows.add(row);
            }
        } finally {
            reader.close();
        }
        return rows;
    }

    private static String csv(String text) {
        if (text == null) {
            text = "";
        }
        return "\"" + text.replace("\"", "\"\"") + "\"";
    }

    private static Map<String, String> parseArgs(String[] args) {
        Map<String, String> result = new HashMap<String, String>();
        for (int i = 0; i < args.length; i++) {
            String arg = args[i];
            if (arg.startsWith("--")) {
                arg = arg.substring(2);
            } else if (arg.startsWith("-")) {
                arg = arg.substring(1);
            }
            int equals = arg.indexOf('=');
            if (equals >= 0) {
                String key = arg.substring(0, equals);
                String value = arg.substring(equals + 1);
                if (value.length() == 0 && i + 1 < args.length) {
                    if (args[i + 1].equals("=") && i + 2 < args.length) {
                        i++;
                    }
                    if (i + 1 < args.length && !args[i + 1].startsWith("-")) {
                        value = args[++i];
                    }
                }
                result.put(key, value);
            } else if (i + 1 < args.length && args[i + 1].equals("=") &&
                i + 2 < args.length) {
                i++;
                result.put(arg, args[++i]);
            } else if (i + 1 < args.length && !args[i + 1].startsWith("-")) {
                result.put(arg, args[++i]);
            } else {
                result.put(arg, "true");
            }
        }
        return result;
    }

    private static void writeText(File file, String text) throws Exception {
        File parent = file.getParentFile();
        if (parent != null) {
            parent.mkdirs();
        }
        PrintWriter writer = new PrintWriter(new OutputStreamWriter(
            new FileOutputStream(file), StandardCharsets.UTF_8));
        try {
            writer.print(text);
        } finally {
            writer.close();
        }
    }

    private static String hex(long value) {
        return String.format("0x%08x", value & 0xffffffffL);
    }

    private Function seedFunction(Address address, String name) {
        FunctionManager functions = currentProgram.getFunctionManager();
        Function existing = functions.getFunctionAt(address);
        if (existing != null) {
            return existing;
        }
        try {
            if (currentProgram.getListing().getInstructionAt(address) == null) {
                disassemble(address);
            }
            return createFunction(address, name);
        } catch (Exception e) {
            println("Could not seed function at " + address + ": " + e.getMessage());
            return null;
        }
    }

    private void addResidentComment(Instruction instruction, String text) {
        String old = instruction.getComment(CommentType.EOL);
        String combined = old == null || old.length() == 0 ? text : old + " | " + text;
        instruction.setComment(CommentType.EOL, combined);
    }

    @Override
    public void run() throws Exception {
        Map<String, String> args = parseArgs(getScriptArgs());
        String moduleFileName = args.get("moduleFile");
        String entryCsvName = args.get("entryCsv");
        String candidateCsvName = args.get("candidateCsv");
        String mainInventoryName = args.get("mainInventory");
        String outputRootName = args.get("outputRoot");

        if (moduleFileName == null || entryCsvName == null || outputRootName == null) {
            throw new IllegalArgumentException(
                "Required script arguments: -moduleFile, -entryCsv, -outputRoot");
        }

        File moduleFile = new File(moduleFileName);
        String module = moduleFile.getName();
        List<Row> entryRows = readCsv(new File(entryCsvName));
        Row entryRow = null;
        for (Row row : entryRows) {
            if (value(row, "file").equalsIgnoreCase(module)) {
                entryRow = row;
                break;
            }
        }
        if (entryRow == null) {
            throw new IllegalArgumentException("No authoritative entry row for " + module);
        }

        long expectedBase = parseNumber(value(entryRow, "load_base"));
        long expectedSize = parseNumber(value(entryRow, "size_bytes"));
        long expectedEntry = parseNumber(value(entryRow, "entry_address"));
        long expectedId = parseNumber(value(entryRow, "stage_id"));
        if (expectedBase != OVERLAY_BASE) {
            throw new IllegalArgumentException("Manifest base is not 0x801d8000");
        }

        Program program = currentProgram;
        Listing listing = program.getListing();
        MemoryBlock block = program.getMemory().getBlock(toAddr(OVERLAY_BASE));
        if (block == null || block.getStart().getOffset() != OVERLAY_BASE) {
            throw new IllegalStateException(
                "Raw overlay was not imported at 0x801d8000; refusing analysis");
        }
        if (block.getSize() != expectedSize) {
            throw new IllegalStateException("Imported size does not match manifest for " + module);
        }

        long moduleId = program.getMemory().getInt(toAddr(OVERLAY_BASE)) & 0xffffffffL;
        if (moduleId != expectedId) {
            throw new IllegalStateException(
                "Module ID mismatch: binary=" + moduleId + " manifest=" + expectedId);
        }

        // The ID is metadata, never the first instruction.
        listing.clearCodeUnits(toAddr(OVERLAY_BASE), toAddr(OVERLAY_BASE + 3), false);
        createData(toAddr(OVERLAY_BASE), new DWordDataType());
        Data moduleIdData = listing.getDataAt(toAddr(OVERLAY_BASE));
        if (moduleIdData == null || moduleIdData.getLength() != 4) {
            throw new IllegalStateException("Module ID was not defined as a 4-byte data item");
        }

        long entryOffset = parseNumber(value(entryRow, "code_start_offset"));
        if (expectedEntry != OVERLAY_BASE + entryOffset) {
            throw new IllegalStateException("Entry/base arithmetic mismatch for " + module);
        }
        seedFunction(toAddr(expectedEntry), "MM8_overlay_entry_" + value(entryRow, "stage_id"));
        Function entryFunction = program.getFunctionManager().getFunctionAt(toAddr(expectedEntry));
        if (entryFunction == null) {
            throw new IllegalStateException(
                "Verified entry address was not recognized as a function entry: " +
                hex(expectedEntry));
        }

        // The separate candidate file is read as evidence, but only verified
        // entries and validated direct call targets are made into functions.
        List<Row> candidates = readCsv(candidateCsvName == null ? null : new File(candidateCsvName));
        int moduleCandidateCount = 0;
        for (Row row : candidates) {
            if (value(row, "file").equalsIgnoreCase(module) &&
                !value(row, "candidate_kind").equals("overlay_entry")) {
                moduleCandidateCount++;
            }
        }

        Map<String, String> residentNames = new HashMap<String, String>();
        Map<String, String> residentClasses = new HashMap<String, String>();
        List<Row> mainRows = readCsv(mainInventoryName == null ? null : new File(mainInventoryName));
        for (Row row : mainRows) {
            String address = value(row, "address");
            if (address.length() != 0) {
                String normalized = normalizeAddress(address);
                residentNames.put(normalized, value(row, "name"));
                residentClasses.put(normalized, value(row, "classification"));
            }
        }

        File moduleRoot = new File(outputRootName, module.substring(0, module.lastIndexOf('.')));
        moduleRoot.mkdirs();
        File residentCsv = new File(moduleRoot, "resident_references.csv");
        PrintWriter residentWriter = new PrintWriter(new OutputStreamWriter(
            new FileOutputStream(residentCsv), StandardCharsets.UTF_8));
        residentWriter.println("caller,target,name,classification");
        File unresolvedCsv = new File(moduleRoot, "unresolved_calls.csv");
        PrintWriter unresolvedWriter = new PrintWriter(new OutputStreamWriter(
            new FileOutputStream(unresolvedCsv), StandardCharsets.UTF_8));
        unresolvedWriter.println("caller,target,reference_type,reason");

        int seededCalls = 0;
        int residentReferenceCount = 0;
        int callbackReferenceCount = 0;
        int unresolvedDirectCallCount = 0;
        InstructionIterator instructions = listing.getInstructions(true);
        while (instructions.hasNext()) {
            monitor.checkCancelled();
            Instruction instruction = instructions.next();
            for (Reference reference : instruction.getReferencesFrom()) {
                Address target = reference.getToAddress();
                String targetKey = normalizeAddress(target.toString());
                String residentName = residentNames.get(targetKey);
                boolean directCall = reference.getReferenceType().isCall();
                long targetOffset = target.getOffset() - OVERLAY_BASE;
                boolean overlayTarget = targetOffset >= 0 && targetOffset < expectedSize;
                if (target.equals(toAddr(CALLBACK_ADDRESS))) {
                    callbackReferenceCount++;
                }
                if (residentName != null) {
                    residentReferenceCount++;
                    residentWriter.println(
                        csv(instruction.getAddress().toString()) + "," +
                        csv(target.toString()) + "," +
                        csv(residentName) + "," +
                        csv(residentClasses.get(targetKey)));
                    addResidentComment(instruction,
                        "resident " + residentName + " [" + target + "]");
                }

                if (directCall && target.equals(toAddr(CALLBACK_ADDRESS))) {
                    // The callback boundary remains a research item.  Do not
                    // promote it merely because a direct call reference exists.
                    unresolvedDirectCallCount++;
                    unresolvedWriter.println(
                        csv(instruction.getAddress().toString()) + "," +
                        csv(target.toString()) + "," +
                        csv(reference.getReferenceType().toString()) + "," +
                        csv("callback target intentionally not promoted"));
                } else if (directCall && overlayTarget) {
                    if (seedFunction(target,
                        "MM8_overlay_calltarget_" + target.toString()) != null) {
                        seededCalls++;
                    } else {
                        unresolvedDirectCallCount++;
                        unresolvedWriter.println(
                            csv(instruction.getAddress().toString()) + "," +
                            csv(target.toString()) + "," +
                            csv(reference.getReferenceType().toString()) + "," +
                            csv("overlay target function could not be created"));
                    }
                } else if (directCall && residentName == null) {
                    unresolvedDirectCallCount++;
                    unresolvedWriter.println(
                        csv(instruction.getAddress().toString()) + "," +
                        csv(target.toString()) + "," +
                        csv(reference.getReferenceType().toString()) + "," +
                        csv("direct call target is not in resident inventory"));
                }
            }
        }
        residentWriter.close();
        unresolvedWriter.close();

        Address callback = toAddr(CALLBACK_ADDRESS);
        Instruction callbackInstruction = listing.getInstructionAt(callback);
        Function callbackFunction = program.getFunctionManager().getFunctionContaining(callback);
        String callbackState;
        if (callbackInstruction == null) {
            callbackState = "no_instruction_at_address";
        } else if (callbackFunction == null) {
            callbackState = "instruction_without_function";
        } else if (callbackFunction.getEntryPoint().equals(callback)) {
            callbackState = "function_entry";
        } else {
            callbackState = "inside_function_" + callbackFunction.getEntryPoint();
        }
        File callbackCsv = new File(moduleRoot, "callback_801d9724.csv");
        PrintWriter callbackWriter = new PrintWriter(new OutputStreamWriter(
            new FileOutputStream(callbackCsv), StandardCharsets.UTF_8));
        callbackWriter.println("module,address,file_offset,state,instruction,function");
        String callbackInstructionText = callbackInstruction == null ? "" : callbackInstruction.toString();
        String callbackFunctionText = callbackFunction == null ? "" : callbackFunction.getEntryPoint().toString();
        callbackWriter.println(csv(module) + "," + csv(hex(CALLBACK_ADDRESS)) + "," +
            csv(hex(CALLBACK_ADDRESS - OVERLAY_BASE)) + "," + csv(callbackState) + "," +
            csv(callbackInstructionText) + "," + csv(callbackFunctionText));
        callbackWriter.close();

        StringBuilder summary = new StringBuilder();
        summary.append("module=").append(module).append('\n');
        summary.append("module_id=").append(moduleId).append('\n');
        summary.append("load_base=").append(hex(OVERLAY_BASE)).append('\n');
        summary.append("entry=").append(hex(expectedEntry)).append('\n');
        summary.append("entry_offset=").append(hex(entryOffset)).append('\n');
        summary.append("module_id_data=dword").append('\n');
        summary.append("entry_function=").append(entryFunction.getEntryPoint()).append('\n');
        summary.append("callback_801d9724_state=").append(callbackState).append('\n');
        summary.append("callback_801d9724_references=").append(callbackReferenceCount).append('\n');
        summary.append("candidate_rows_not_automatically_promoted=").append(moduleCandidateCount).append('\n');
        summary.append("validated_overlay_call_targets_seeded=").append(seededCalls).append('\n');
        summary.append("resident_references_resolved=").append(residentReferenceCount).append('\n');
        summary.append("unresolved_direct_call_references=").append(unresolvedDirectCallCount).append('\n');
        summary.append("unresolved_call_report=").append(unresolvedCsv.getAbsolutePath()).append('\n');
        summary.append("function_count_after_seeding=")
            .append(program.getFunctionManager().getFunctionCount()).append('\n');
        summary.append("main_inventory=").append(mainInventoryName == null ? "missing" : mainInventoryName).append('\n');
        summary.append("policy=only verified entry and direct call targets were promoted to functions\n");
        writeText(new File(moduleRoot, "analysis_summary.txt"), summary.toString());

        println("MM8 overlay import analysis complete: " + module);
        println("Entry: " + hex(expectedEntry));
        println("Validated overlay call targets seeded: " + seededCalls);
        println("Resident references resolved: " + residentReferenceCount);
        println("Callback references to 0x801D9724: " + callbackReferenceCount);
        if (unresolvedDirectCallCount != 0) {
            println("WARNING: unresolved direct call references: " + unresolvedDirectCallCount);
        }
        println("0x801D9724: " + callbackState);
    }
}
