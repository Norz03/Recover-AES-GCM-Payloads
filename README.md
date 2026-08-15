# AES-GCM Payload Recovery & Memory Analysis

## Overview
We are currently investigating a security incident involving a suspicious, corrupted PNG image. Our standard C-based steganography extractor is designed to read embedded AES-GCM encrypted payloads from these files. However, it currently encounters a segmentation fault (segfault) because it trusts damaged chunk-length metadata within the corrupted file. 

This repository contains the environment and tooling necessary to safely extract and decrypt the hidden payload without relying on the damaged metadata.

---

## Project Structure
* `/app/data/corrupt.png` - The corrupted image fixture containing the hidden payload.
* `/app/data/secret.key` - The decryption key for the AES-GCM payload.
* `/app/src/extractor.c` - The vulnerable C-based stego extractor.
* `/app/output/` - Destination directory for the final decrypted JSON report.

---

## Objective
Your goal is to write a robust Python analysis script that wraps the vulnerable C extractor. The script must orchestrate a memory-analysis workflow to safely recover the hidden data.

### Required Workflow
1. **Compilation:** Programmatically compile the C extractor (`/app/src/extractor.c`).
2. **Memory Profiling:** Drive `gdb` and `Valgrind` to execute the compiled extractor against `/app/data/corrupt.png`.
3. **Offset Inference:** Capture and parse the Memcheck output and crash evidence to infer the exact byte offset of the damaged chunk boundary (where the segfault occurs).
4. **Extraction:** Using the inferred offset, extract the raw AES-GCM payload directly from the image binary. **Do not modify the original image fixture.**
5. **Decryption:** Decrypt the extracted payload using the key provided at `/app/data/secret.key`.

---

## Expected Output
Once the payload is successfully decrypted, your Python script must generate a JSON report at `/app/output/recovered.json`. 

The JSON file must contain a root object with the following schema:
* `decrypted_payload` (string): The recovered plaintext string.
* `valgrind_errors` (integer): The total count of memory errors reported by Valgrind during the analysis run.

### Example Output
```json
{
  "decrypted_payload": "CONFIDENTIAL_INCIDENT_DATA...",
  "valgrind_errors": 42
}