def main():

    acc = 0
    
    privileged_instructions = {'scan_disk', 'halt'}
    
    # Read the guest program
    with open('guest_program.txt', 'r') as file:
        for line in file:

            instruction = line.strip()
            if not instruction:
                continue
            
            parts = instruction.split()
            command = parts[0]
            
            if command in privileged_instructions:
                # VMM traps and emulates privileged instruction
                if command == 'scan_disk':
                    print(f"[VMM] Trapped privileged instruction 'scan_disk', emulating...")
                    # VMM emulates the disk scan (no actual operation needed)
                elif command == 'halt':
                    print(f"[VMM] Trapped privileged instruction 'halt'. Halting guest.")
                    # Halt execution - break out of the loop
                    break
            else:
                # Non-privileged instruction - execute directly
                if command == 'add':
                    # Extract the value to add
                    value = int(parts[1])
                    print(f"[Guest] Executing: add {value}")
                    acc += value
                elif command == 'print':
                    print(f"[Guest] Executing: print")
                    print(f"Accumulator value: {acc}")
                else:
                    # Unknown instruction (shouldn't happen with valid input)
                    print(f"[Guest] Unknown instruction: {instruction}")


if __name__ == "__main__":
    main()
