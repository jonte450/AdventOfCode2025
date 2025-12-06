from functools import reduce
import operator

def cephalopod_math(worksheet):
    lines = worksheet.splitlines()
    if not lines:
        return 0
    
    # bottom row has operators
    op_row = lines[-1]
    rows = lines[:-1]
    max_len = max(len(r) for r in lines)
    
    # pad rows so all have same length
    rows = [r.ljust(max_len) for r in rows]
    op_row = op_row.ljust(max_len)
    
    grand_total = 0
    i = 0
    problems = []
    
    # find contiguous columns (problems)
    while i < max_len:
        if any(rows[r][i] != ' ' for r in range(len(rows))):
            start = i
            while i < max_len and any(rows[r][i] != ' ' for r in range(len(rows))):
                i += 1
            end = i
            problems.append((start, end))
        else:
            i += 1
    
    # read problems right-to-left
    for start, end in reversed(problems):
        # extract numbers
        numbers = []
        for r in rows:
            num_str = ''.join(r[c] for c in range(start, end)).strip()
            if num_str:
                numbers.append(int(num_str))
        
        # find operator (last non-space in column group at bottom row)
        op = None
        for c in range(end-1, start-1, -1):
            if op_row[c] in '+*':
                op = op_row[c]
                break
        if not op:
            raise ValueError(f"No operator found in columns {start}-{end}")
        
        # compute result
        if op == '+':
            res = sum(numbers)
        else:
            res = reduce(operator.mul, numbers)
        
        grand_total += res

    return grand_total


# Example
worksheet = """123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +  """

print(cephalopod_math(worksheet))
