from collections import deque

def solve(tape_input, transitions_file):
    initial_tape = list(tape_input)
    
    transitions = {}
    with open(transitions_file, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 5:
                cs, c_sym, n_sym, dir_, ns = parts
                if (cs, c_sym) not in transitions:
                    transitions[(cs, c_sym)] = []
                transitions[(cs, c_sym)].append((n_sym, dir_, ns))
                
    def state_to_string(tape, head, state):
        tape_str = "".join(tape)
        min_len = head + 1
        trimmed = tape_str.rstrip('_')
        if len(trimmed) < min_len:
            trimmed = tape_str[:min_len]
        head_str = " " * head + "^"
        return f"{trimmed} {state}\n{head_str}"

    queue = deque()
    queue.append((initial_tape, 0, 'init', [state_to_string(initial_tape, 0, 'init')]))
    
    while queue:
        tape, head, state, path = queue.popleft()
        
        if state.startswith('halt'):
            for step in path:
                print(step)
            return
            
        symbol = tape[head]
        
        if (state, symbol) in transitions:
            for n_sym, dir_, ns in transitions[(state, symbol)]:
                new_tape = list(tape)
                new_tape[head] = n_sym
                new_head = head
                
                if dir_ == 'R':
                    new_head += 1
                    if new_head == len(new_tape):
                        new_tape.append('_')
                elif dir_ == 'L':
                    if new_head == 0:
                        new_tape.insert(0, '_')
                    else:
                        new_head -= 1
                elif dir_ == '*':
                    pass
                
                new_path = list(path)
                new_path.append(state_to_string(new_tape, new_head, ns))
                queue.append((new_tape, new_head, ns, new_path))