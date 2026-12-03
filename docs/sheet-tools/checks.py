"""Recompute the answers I asked the chat model for, from the same made-up monthly totals, so its numbers can be checked.
Spreadsheet equivalents (A=month, B=region, C=sales) are printed next to each result."""
T = {("Mar", "North"): 1240, ("Mar", "South"): 980, ("Apr", "North"): 1410, ("Apr", "South"): 1150, ("May", "North"): 1620, ("May", "South"): 1390}
best = max(T, key=T.get)
month = {m: sum(v for (mm, _), v in T.items() if mm == m) for m in ("Mar", "Apr", "May")}
growth = (month["May"] / month["Mar"] - 1) * 100
print(f"best month+region: {best[0]} {best[1]} = {T[best]}   =INDEX(A2:A7, MATCH(MAX(C2:C7), C2:C7, 0)) & \" \" & INDEX(B2:B7, MATCH(MAX(C2:C7), C2:C7, 0))")
for m, v in month.items(): print(f"{m} total = {v}   =SUMIF(A2:A7, \"{m}\", C2:C7)")
print(f"Mar->May growth = {growth:.1f}%   =SUMIF(A2:A7,\"May\",C2:C7)/SUMIF(A2:A7,\"Mar\",C2:C7)-1")
